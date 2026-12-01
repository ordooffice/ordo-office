; OrdoOffice o'rnatuvchisi (Inno Setup 6)
#ifndef APPVER
  #define APPVER "0.9"
#endif

[Setup]
AppId={{70C6A8D1-2B36-4587-AC7D-22C2676613ED}
AppName=OrdoOffice
AppVersion={#APPVER}
AppVerName=OrdoOffice {#APPVER}
AppPublisher=Ordo
AppPublisherURL=https://github.com/ordooffice/ordo-office
DefaultDirName={localappdata}\Programs\OrdoOffice
DefaultGroupName=OrdoOffice
DisableProgramGroupPage=yes
DisableDirPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\out
OutputBaseFilename=OrdoOffice-Ornatish-{#APPVER}
SetupIconFile=..\OrdoOffice\ordo.ico
UninstallDisplayIcon={app}\program\OrdoOffice.exe
UninstallDisplayName=OrdoOffice
Compression=lzma2/max
SolidCompression=yes
LZMANumBlockThreads=4
WizardStyle=modern
WizardImageFile=wiz0.bmp,wiz1.bmp,wiz2.bmp
WizardSmallImageFile=wizs0.bmp,wizs1.bmp,wizs2.bmp
CloseApplications=yes
ChangesAssociations=yes
ShowLanguageDialog=no

[Languages]
Name: "uz"; MessagesFile: "Uzbek-yangi.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:DesktopIcon}"; GroupDescription: "{cm:Extra}"
Name: "assoc"; Description: "{cm:Associate}"; GroupDescription: "{cm:Extra}"

[Files]
Source: "..\OrdoOffice\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\dotnet-desktop.exe"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: NeedsDotNet

[Icons]
Name: "{autoprograms}\OrdoOffice"; Filename: "{app}\program\OrdoOffice.exe"; WorkingDir: "{app}\program"
Name: "{autodesktop}\OrdoOffice"; Filename: "{app}\program\OrdoOffice.exe"; WorkingDir: "{app}\program"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Docs"; ValueType: string; ValueData: "{cm:DocsName}"; Flags: uninsdeletekey; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Docs\DefaultIcon"; ValueType: string; ValueData: "{app}\program\OrdoOffice.exe,0"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Docs\shell\open\command"; ValueType: string; ValueData: """{app}\program\OrdoOffice.exe"" ""%1"""; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Sheets"; ValueType: string; ValueData: "{cm:SheetsName}"; Flags: uninsdeletekey; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Sheets\DefaultIcon"; ValueType: string; ValueData: "{app}\program\OrdoOffice.exe,0"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Sheets\shell\open\command"; ValueType: string; ValueData: """{app}\program\OrdoOffice.exe"" ""%1"""; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.odt\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.docx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.doc\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.rtf\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.txt\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.ods\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.xlsx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.xls\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.csv\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc

[Run]
Filename: "{tmp}\dotnet-desktop.exe"; Parameters: "/install /quiet /norestart"; StatusMsg: "{cm:DotNet}"; Flags: shellexec waituntilterminated; Check: NeedsDotNet
Filename: "{app}\program\OrdoOffice.exe"; Description: "{cm:Launch}"; Flags: nowait postinstall skipifsilent

[Code]
function NeedsDotNet: Boolean;
var FR: TFindRec;
begin
  Result := True;
  if FindFirst(ExpandConstant('{commonpf64}\dotnet\shared\Microsoft.WindowsDesktop.App\8.*'), FR) then
  begin
    Result := False;
    FindClose(FR);
  end;
end;
