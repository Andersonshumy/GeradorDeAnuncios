@echo off
setlocal
title Build - Gerador de Anuncios
echo ============================================
echo  Gerador Automatico de Anuncios - Build
echo ============================================
echo.

REM 1) Verifica se o Python esta instalado
where python >nul 2>nul
if errorlevel 1 (
    echo [ERRO] Python nao encontrado no PATH.
    echo Instale o Python em https://www.python.org/downloads/
    echo e marque a opcao "Add python.exe to PATH" durante a instalacao.
    pause
    exit /b 1
)

REM 2) Instala o PyInstaller se necessario
python -m pip show pyinstaller >nul 2>nul
if errorlevel 1 (
    echo Instalando PyInstaller...
    python -m pip install --upgrade pip
    python -m pip install pyinstaller
)

REM 3) Limpa builds anteriores
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist GeradorDeAnuncios.spec del /q GeradorDeAnuncios.spec

REM 4) Gera o executavel (onefile, sem console, com icone)
echo.
echo Gerando executavel...
python -m PyInstaller --noconfirm --onefile --windowed ^
    --name "GeradorDeAnuncios" ^
    --icon "assets\icon.ico" ^
    --add-data "assets;assets" ^
    gerador_anuncios.py

if errorlevel 1 (
    echo [ERRO] Falha ao gerar o executavel.
    pause
    exit /b 1
)

echo.
echo Executavel gerado em dist\GeradorDeAnuncios.exe
echo.

REM 5) Gera o instalador com NSIS (se estiver instalado)
where makensis >nul 2>nul
if errorlevel 1 (
    echo [AVISO] NSIS (makensis) nao encontrado no PATH.
    echo Baixe em https://nsis.sourceforge.io/Download e instale.
    echo Depois rode novamente este build.bat, ou execute manualmente:
    echo    makensis installer.nsi
    pause
    exit /b 0
)

echo Gerando instalador com NSIS...
makensis installer.nsi

if errorlevel 1 (
    echo [ERRO] Falha ao gerar o instalador.
    pause
    exit /b 1
)

echo.
echo ============================================
echo  Build concluido com sucesso!
echo  Instalador: GeradorDeAnuncios_Setup.exe
echo ============================================
pause
