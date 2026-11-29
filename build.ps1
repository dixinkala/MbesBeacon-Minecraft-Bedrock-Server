# MbesBeacon Build Script
# Usage: .\build.ps1 [-SkipSign] [-NoClean]
# Description: Build MbesBeacon.exe with optional digital signature

param(
    [switch]$SkipSign,
    [switch]$NoClean
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

Write-Host "========================================"
Write-Host "  MbesBeacon Build Script"
Write-Host "========================================"
Write-Host ""

# Step 1: Check PyInstaller
Write-Host "[1/3] Checking PyInstaller..."
try {
    $pyinstallerVersion = python -m PyInstaller --version 2>&1
    if ($LASTEXITCODE -ne 0) { throw "PyInstaller not available" }
    Write-Host "  PyInstaller version: $pyinstallerVersion"
} catch {
    Write-Host "  PyInstaller not found, installing..."
    python -m pip install pyinstaller
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Failed to install PyInstaller."
        exit 1
    }
}

# Step 2: Build EXE
Write-Host ""
Write-Host "[2/3] Building EXE..."
$cleanArg = if ($NoClean) { "" } else { "--clean" }
python -m PyInstaller --noconfirm $cleanArg BedrockServerManager.spec
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "[ERROR] PyInstaller build failed (exit code $LASTEXITCODE)."
    exit 1
}

# 产物名必须与 spec 的 EXE(name=...) 以及 ci.yml 保持一致
$exePath = Join-Path $scriptDir "dist\MbesBeacon.exe"
if (-not (Test-Path $exePath)) {
    Write-Host ""
    Write-Host "[ERROR] Build failed: dist\MbesBeacon.exe not found. Check the spec name and PyInstaller output above."
    exit 1
}

# Step 3: Digital Signature
Write-Host ""
Write-Host "[3/3] Digital Signature..."

$signed = $false
$signingFailed = $false

if (-not $SkipSign) {
    # Get certificate password
    $certPass = $env:CERT_PASS

    # 证书查找顺序：$env:MBES_CERT_PATH > 用户目录下的加密位置 > 仓库根目录
    # 默认位置不在仓库内，避免私钥被误提交
    $userCertPath = Join-Path $env:USERPROFILE ".mbesbeacon\certs\MbesBeacon.pfx"
    $mbesCertPath = if ($env:MBES_CERT_PATH) {
        $env:MBES_CERT_PATH
    } elseif (Test-Path $userCertPath) {
        $userCertPath
    } else {
        Join-Path $scriptDir "MbesBeacon.pfx"
    }
    if (Test-Path $mbesCertPath) {
        Write-Host "  Found self-signed certificate: $mbesCertPath"
        if (-not $certPass) {
            Write-Host "  [WARNING] CERT_PASS environment variable not set, skipping signature"
            Write-Host "  [TIP] Run: `$env:CERT_PASS = `"your_password`"; .\build.ps1"
        } else {
            Write-Host "  Signing EXE..."
            try {
                $cert = New-Object System.Security.Cryptography.X509Certificates.X509Certificate2
                $cert.Import($mbesCertPath, $certPass, [System.Security.Cryptography.X509Certificates.X509KeyStorageFlags]::Exportable)
                $signature = Set-AuthenticodeSignature -FilePath $exePath -Certificate $cert -TimestampServer "http://timestamp.digicert.com" -HashAlgorithm SHA256
                # UnknownError 通常表示证书链不受信任（自签证书的常态），
                # 签名确实写入了文件，但不应宣称"签名有效"。
                if ($signature.Status -eq "Valid") {
                    Write-Host "  [SUCCESS] EXE signed (SHA256 + RFC3161 timestamp)"
                    $signed = $true
                } elseif ($signature.Status -eq "UnknownError") {
                    Write-Host "  [WARNING] Signature written but certificate is not trusted (self-signed)."
                    Write-Host "  [WARNING] SmartScreen will still warn users; only a CA-issued cert removes it."
                    $signed = $true
                } else {
                    Write-Host "  [ERROR] Signature failed: $($signature.StatusMessage)"
                    $signingFailed = $true
                }
            } catch {
                Write-Host "  [ERROR] Signature failed: $_"
                $signingFailed = $true
            }
        }
    }

    # Try cert.pfx if MbesBeacon.pfx not found or signing failed
    if (-not $signed) {
        $certPath = Join-Path $scriptDir "cert.pfx"
        if (Test-Path $certPath) {
            Write-Host "  Found commercial certificate: cert.pfx"
            if (-not $certPass) {
                Write-Host "  [WARNING] CERT_PASS environment variable not set, skipping signature"
                Write-Host "  [TIP] Run: `$env:CERT_PASS = `"your_password`"; .\build.ps1"
            } else {
                Write-Host "  Signing EXE..."
                try {
                    $cert = New-Object System.Security.Cryptography.X509Certificates.X509Certificate2
                    $cert.Import($certPath, $certPass, [System.Security.Cryptography.X509Certificates.X509KeyStorageFlags]::Exportable)
                    $signature = Set-AuthenticodeSignature -FilePath $exePath -Certificate $cert -TimestampServer "http://timestamp.digicert.com" -HashAlgorithm SHA256
                    if ($signature.Status -eq "Valid") {
                        Write-Host "  [SUCCESS] EXE signed (SHA256 + RFC3161 timestamp)"
                        $signed = $true
                    } elseif ($signature.Status -eq "UnknownError") {
                        Write-Host "  [WARNING] Signature written but certificate chain is not trusted."
                        $signed = $true
                    } else {
                        Write-Host "  [ERROR] Signature failed: $($signature.StatusMessage)"
                        $signingFailed = $true
                    }
                } catch {
                    Write-Host "  [ERROR] Signature failed: $_"
                    $signingFailed = $true
                }
            }
        }
    }
}

# Fallback: a code-signing certificate installed in CurrentUser\My
# (create_cert.ps1 imports it there, so no PFX file is required).
if (-not $signed -and -not $signingFailed) {
    $storeCert = Get-ChildItem Cert:\CurrentUser\My -CodeSigningCert -ErrorAction SilentlyContinue |
        Where-Object { $_.HasPrivateKey } | Select-Object -First 1
    if ($storeCert) {
        Write-Host "  Found code-signing certificate in CurrentUser store: $($storeCert.Subject)"
        try {
            $signature = Set-AuthenticodeSignature -FilePath $exePath -Certificate $storeCert `
                -TimestampServer "http://timestamp.digicert.com" -HashAlgorithm SHA256
            if ($signature.Status -eq "Valid" -or $signature.Status -eq "UnknownError") {
                Write-Host "  [SUCCESS] EXE signed with CurrentUser certificate (SHA256 + RFC3161 timestamp)"
                $signed = $true
            } else {
                Write-Host "  [ERROR] Signature failed: $($signature.StatusMessage)"
                $signingFailed = $true
            }
        } catch {
            Write-Host "  [ERROR] Signature failed: $_"
            $signingFailed = $true
        }
    }
}

if (-not $signed) {
    Write-Host "  [TIP] No certificate found, skipping digital signature"
    Write-Host "  [TIP] SmartScreen warning will appear on first run"
    Write-Host "  [TIP] To sign, run: .\create_cert.ps1 to generate self-signed certificate"
}

# Cleanup build directory
if (-not $NoClean) {
    $buildDir = Join-Path $scriptDir "build"
    if (Test-Path $buildDir) {
        Remove-Item $buildDir -Recurse -Force
        Write-Host ""
        Write-Host "  Build directory cleaned"
    }
}

# Summary
Write-Host ""
Write-Host "========================================"
Write-Host "  Build Complete!"
Write-Host "========================================"
Write-Host ""

$exeFile = Get-Item $exePath
$sha256 = (Get-FileHash $exePath -Algorithm SHA256).Hash.ToLower()
"$sha256  $($exeFile.Name)" | Set-Content -Encoding ascii "$exePath.sha256"
Write-Host "  Output: $($exeFile.Name)"
Write-Host "  SHA256: $sha256"
Write-Host "  Size: $([math]::Round($exeFile.Length/1MB, 2)) MB"
Write-Host "  Version: $($exeFile.VersionInfo.FileVersion)"
Write-Host "  Product: $($exeFile.VersionInfo.ProductName)"
Write-Host "  Created: $($exeFile.LastWriteTime)"

if ($signed) {
    Write-Host "  Signature: Signed"
} else {
    Write-Host "  Signature: Not signed"
}

if ($signingFailed) {
    Write-Host "[ERROR] Code signing failed; build artifact is not releasable."
    exit 1
}

Write-Host ""
Write-Host "Usage:"
Write-Host "  Set password: `$env:CERT_PASS = `"your_password`""
Write-Host "  Build: .\build.ps1"
Write-Host "  Build without sign: .\build.ps1 -SkipSign"
Write-Host "  Build without clean: .\build.ps1 -NoClean"
Write-Host ""
