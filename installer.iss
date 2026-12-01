#define MyAppName "Vansand Notice Manager"
#define MyAppVersion "0.0.1"
#define MyAppPublisher "Vansand Games"
#define MyAppURL "https://vansandgames.github.io/vansandgames/"
#define MyAppExeName "Vansand Notice Manager.exe"
#define ProjectDir "C:\Users\Admin\Desktop\Vansand Notice Manager"

[Setup]
AppId={{D30AAB06-C746-4F6D-AF6D-1AF42ED97E6B}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}

DefaultDirName={autopf}\{#MyAppName}
UninstallDisplayIcon={app}\{#MyAppExeName}

PrivilegesRequired=admin
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

DisableProgramGroupPage=yes
OutputDir={#ProjectDir}\installer
OutputBaseFilename=Vansand Notice Manager Setup
SetupIconFile={#ProjectDir}\icon.ico

WizardStyle=modern
SolidCompression=yes

Uninstallable=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Tasks]
Name: "python"; Description: "Установить Python 3.14 для всех пользователей"; GroupDescription: "Дополнительные компоненты:"; Check: not IsPython314Installed
Name: "desktopicon"; Description: "Создать ярлык на рабочем столе"; GroupDescription: "Дополнительные компоненты:"; Flags: unchecked

[Files]
Source: "{#ProjectDir}\dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion

Source: "{#ProjectDir}\extras\python-3.14.10-amd64.exe"; DestDir: "{tmp}"; Flags: deleteafterinstall; Tasks: python

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]
Filename: "{tmp}\python-3.14.10-amd64.exe"; Parameters: "/quiet InstallAllUsers=1 PrependPath=1 Include_launcher=1"; StatusMsg: "Устанавливается Python 3.14..."; Flags: waituntilterminated; Tasks: python

Filename: "{app}\{#MyAppExeName}"; Description: "Запустить Vansand Notice Manager"; Flags: postinstall nowait skipifsilent

[Code]

function IsPython314Installed: Boolean;
begin
  Result :=
    RegKeyExists(HKLM64, 'SOFTWARE\Python\PythonCore\3.14\InstallPath') or
    RegKeyExists(HKCU64, 'SOFTWARE\Python\PythonCore\3.14\InstallPath');
end;
