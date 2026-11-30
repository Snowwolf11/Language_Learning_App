; Inno-Setup-Skript: baut aus dist\Hola Spanisch\ ein Setup-Programm für Windows.
; Installiert ohne Administratorrechte nach %LOCALAPPDATA%\Programs\Hola Spanisch.
; Der Lernfortschritt liegt getrennt in %APPDATA%\LanguageLearningApp und bleibt bei
; Updates und sogar beim Deinstallieren erhalten.

#define AppName "Hola Spanisch"
#define AppExe "Hola Spanisch.exe"
#define AppVersion GetEnv("APP_VERSION")

[Setup]
AppId={{8B5B1C6E-4F3A-4C1E-9E7B-2A1D5C3F9A10}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher=Snowwolf11
AppPublisherURL=https://github.com/Snowwolf11/Language_Learning_App
DefaultDirName={localappdata}\Programs\{#AppName}
DisableProgramGroupPage=yes
DisableDirPage=yes
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=Hola-Spanisch-Windows-Setup
SetupIconFile=icon.ico
UninstallDisplayIcon={app}\{#AppExe}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes

[Languages]
Name: "german"; MessagesFile: "compiler:Languages\German.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[InstallDelete]
; alte Programmdateien vor einem Update entfernen (nur das Programm, nie die Lerndaten)
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "..\dist\{#AppName}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
