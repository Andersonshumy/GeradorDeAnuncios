; ==========================================================================
;  Instalador - Gerador Automatico de Anuncios
;  Compilar com: makensis installer.nsi
;  (requer NSIS instalado -> https://nsis.sourceforge.io/Download)
; ==========================================================================

!include "MUI2.nsh"

; ---------------------------- Informacoes gerais -------------------------
!define APP_NAME        "Gerador de Anuncios"
!define APP_NAME_FULL    "Gerador Automatico de Anuncios"
!define APP_VERSION      "1.0.0"
!define APP_PUBLISHER    "Gerador de Anuncios"
!define APP_EXE          "GeradorDeAnuncios.exe"
!define APP_ICON          "assets\icon.ico"

Name "${APP_NAME_FULL}"
OutFile "GeradorDeAnuncios_Setup.exe"
InstallDir "$PROGRAMFILES\${APP_NAME}"
InstallDirRegKey HKCU "Software\${APP_NAME}" "InstallDir"
RequestExecutionLevel admin
Unicode true

; ------------------------------- Visual -----------------------------------
!define MUI_ABORTWARNING
!define MUI_ICON   "${APP_ICON}"
!define MUI_UNICON "${APP_ICON}"
!define MUI_WELCOMEFINISHPAGE_BITMAP "${NSISDIR}\Contrib\Graphics\Wizard\orange.bmp"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_RUN "$INSTDIR\${APP_EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "Abrir o Gerador de Anuncios agora"
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

!insertmacro MUI_LANGUAGE "PortugueseBR"

; ------------------------------- Secao principal ---------------------------
Section "Instalar" SEC01
    SetOutPath "$INSTDIR"

    ; Arquivo principal gerado pelo PyInstaller
    File "dist\${APP_EXE}"

    ; Icone (usado nos atalhos)
    SetOutPath "$INSTDIR\assets"
    File "assets\icon.ico"
    SetOutPath "$INSTDIR"

    ; Grava diretorio de instalacao no registro
    WriteRegStr HKCU "Software\${APP_NAME}" "InstallDir" "$INSTDIR"

    ; Atalhos
    CreateDirectory "$SMPROGRAMS\${APP_NAME}"
    CreateShortCut "$SMPROGRAMS\${APP_NAME}\${APP_NAME_FULL}.lnk" "$INSTDIR\${APP_EXE}" "" "$INSTDIR\assets\icon.ico"
    CreateShortCut "$SMPROGRAMS\${APP_NAME}\Desinstalar.lnk" "$INSTDIR\Uninstall.exe"
    CreateShortCut "$DESKTOP\${APP_NAME_FULL}.lnk" "$INSTDIR\${APP_EXE}" "" "$INSTDIR\assets\icon.ico"

    ; Desinstalador
    WriteUninstaller "$INSTDIR\Uninstall.exe"

    ; Registro em Adicionar/Remover Programas
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayName" "${APP_NAME_FULL}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "UninstallString" "$INSTDIR\Uninstall.exe"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayIcon" "$INSTDIR\assets\icon.ico"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "DisplayVersion" "${APP_VERSION}"
    WriteRegStr HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "Publisher" "${APP_PUBLISHER}"
    WriteRegDWORD HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "NoModify" 1
    WriteRegDWORD HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}" "NoRepair" 1
SectionEnd

; ------------------------------- Desinstalacao ------------------------------
Section "Uninstall"
    Delete "$INSTDIR\${APP_EXE}"
    Delete "$INSTDIR\assets\icon.ico"
    RMDir "$INSTDIR\assets"
    Delete "$INSTDIR\Uninstall.exe"
    RMDir "$INSTDIR"

    Delete "$SMPROGRAMS\${APP_NAME}\${APP_NAME_FULL}.lnk"
    Delete "$SMPROGRAMS\${APP_NAME}\Desinstalar.lnk"
    RMDir "$SMPROGRAMS\${APP_NAME}"
    Delete "$DESKTOP\${APP_NAME_FULL}.lnk"

    DeleteRegKey HKLM "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APP_NAME}"
    DeleteRegKey HKCU "Software\${APP_NAME}"
SectionEnd
