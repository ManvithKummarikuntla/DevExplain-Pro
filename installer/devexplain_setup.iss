[Setup]
AppName=DevExplain Pro
AppVersion=1.0
DefaultDirName={pf}\DevExplain Pro
DefaultGroupName=DevExplain Pro
OutputBaseFilename=DevExplainProSetup
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\desktop_ui\*"; DestDir: "{app}"; Flags: recursesubdirs

[Icons]
Name: "{group}\DevExplain Pro"; Filename: "{app}\desktop_ui.exe"
Name: "{commondesktop}\DevExplain Pro"; Filename: "{app}\desktop_ui.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop icon"; GroupDescription: "Additional icons:"
