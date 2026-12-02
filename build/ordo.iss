; OrdoOffice o'rnatuvchisi (Inno Setup 6)
#ifndef APPVER
  #define APPVER "2.8"
#endif

[Setup]
AppId={{70C6A8D1-2B36-4587-AC7D-22C2676613ED}
AppName=OrdoOffice
AppVersion={#APPVER}
AppVerName=OrdoOffice {#APPVER}
AppPublisher=Ordo
AppPublisherURL=https://www.ordooffice.uz
AppSupportURL=https://www.ordooffice.uz
AppUpdatesURL=https://www.ordooffice.uz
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
Source: "hisobchi.bmp"; Flags: dontcopy

[Icons]
Name: "{autoprograms}\OrdoOffice"; Filename: "{app}\program\OrdoOfficeStart.exe"; WorkingDir: "{app}\program"; IconFilename: "{app}\program\OrdoOffice.exe"; AppUserModelID: "OrdoOffice"
Name: "{autodesktop}\OrdoOffice"; Filename: "{app}\program\OrdoOfficeStart.exe"; WorkingDir: "{app}\program"; IconFilename: "{app}\program\OrdoOffice.exe"; AppUserModelID: "OrdoOffice"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Docs"; ValueType: string; ValueData: "{cm:DocsName}"; Flags: uninsdeletekey; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Docs\DefaultIcon"; ValueType: string; ValueData: "{app}\program\ordo-docs.ico"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Docs\shell\open\command"; ValueType: string; ValueData: """{app}\program\OrdoOfficeStart.exe"" ""%1"""; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Sheets"; ValueType: string; ValueData: "{cm:SheetsName}"; Flags: uninsdeletekey; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Sheets\DefaultIcon"; ValueType: string; ValueData: "{app}\program\ordo-sheets.ico"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Sheets\shell\open\command"; ValueType: string; ValueData: """{app}\program\OrdoOfficeStart.exe"" ""%1"""; Tasks: assoc
; Windows Default apps royxatida OrdoOffice chiqishi uchun
Root: HKCU; Subkey: "Software\OrdoOffice"; Flags: uninsdeletekey; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\Applications\OrdoOfficeStart.exe"; ValueType: string; ValueName: "FriendlyAppName"; ValueData: "OrdoOffice"; Flags: uninsdeletekey
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities"; ValueType: string; ValueName: "ApplicationName"; ValueData: "OrdoOffice"; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities"; ValueType: string; ValueName: "ApplicationDescription"; ValueData: "OrdoDocs, OrdoSheets va OrdoSlides"; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities"; ValueType: string; ValueName: "ApplicationIcon"; ValueData: "{app}\program\OrdoOffice.exe,0"; Tasks: assoc
Root: HKCU; Subkey: "Software\RegisteredApplications"; ValueType: string; ValueName: "OrdoOffice"; ValueData: "Software\OrdoOffice\Capabilities"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".docx"; ValueData: "OrdoOffice.Docs"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.docx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".doc"; ValueData: "OrdoOffice.Docs"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.doc\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".odt"; ValueData: "OrdoOffice.Docs"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.odt\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".rtf"; ValueData: "OrdoOffice.Docs"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.rtf\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".docm"; ValueData: "OrdoOffice.Docs"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.docm\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".dotx"; ValueData: "OrdoOffice.Docs"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.dotx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Docs"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".xlsx"; ValueData: "OrdoOffice.Sheets"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.xlsx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".xls"; ValueData: "OrdoOffice.Sheets"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.xls\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".ods"; ValueData: "OrdoOffice.Sheets"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.ods\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".csv"; ValueData: "OrdoOffice.Sheets"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.csv\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".xlsm"; ValueData: "OrdoOffice.Sheets"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.xlsm\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".xltx"; ValueData: "OrdoOffice.Sheets"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.xltx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Sheets"; Flags: uninsdeletevalue; Tasks: assoc

Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Slides"; ValueType: string; ValueData: "{cm:SlidesName}"; Flags: uninsdeletekey; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Slides\DefaultIcon"; ValueType: string; ValueData: "{app}\program\ordo-slides.ico"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\OrdoOffice.Slides\shell\open\command"; ValueType: string; ValueData: """{app}\program\OrdoOfficeStart.exe"" ""%1"""; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".pptx"; ValueData: "OrdoOffice.Slides"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.pptx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Slides"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".ppt"; ValueData: "OrdoOffice.Slides"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.ppt\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Slides"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".odp"; ValueData: "OrdoOffice.Slides"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.odp\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Slides"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".pps"; ValueData: "OrdoOffice.Slides"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.pps\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Slides"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".ppsx"; ValueData: "OrdoOffice.Slides"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.ppsx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Slides"; Flags: uninsdeletevalue; Tasks: assoc
Root: HKCU; Subkey: "Software\OrdoOffice\Capabilities\FileAssociations"; ValueType: string; ValueName: ".potx"; ValueData: "OrdoOffice.Slides"; Tasks: assoc
Root: HKCU; Subkey: "Software\Classes\.potx\OpenWithProgids"; ValueType: none; ValueName: "OrdoOffice.Slides"; Flags: uninsdeletevalue; Tasks: assoc
[Run]
Filename: "{sys}\ie4uinit.exe"; Parameters: "-show"; Flags: runhidden nowait skipifdoesntexist
Filename: "{tmp}\dotnet-desktop.exe"; Parameters: "/install /quiet /norestart"; StatusMsg: "{cm:DotNet}"; Flags: shellexec waituntilterminated; Check: NeedsDotNet
Filename: "{app}\program\OrdoOfficeStart.exe"; Description: "{cm:Launch}"; Flags: nowait postinstall skipifsilent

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

// Chiqish tasdig'i: Windows'ning Da/Net tugmalari o'rniga o'zbekcha tugmalar
procedure CancelButtonClick(CurPageID: Integer; var Cancel, Confirm: Boolean);
begin
  Confirm := False;
  Cancel := TaskDialogMsgBox(CustomMessage('ExitAsk'),
    CustomMessage('ExitText1') + #13#10#13#10 + CustomMessage('ExitText2'),
    mbConfirmation, MB_YESNO, [CustomMessage('ExitYes'), CustomMessage('ExitNo')], 0) = IDYES;
end;

// Oxirgi sahifada hamkor qatori: THE HISOBCHI (sayt havolasi bosilsa brauzerda ochiladi)
procedure HamkorClick(Sender: TObject);
var E: Integer;
begin
  ShellExec('open', 'https://www.thehisobchi.uz', '', '', SW_SHOWNORMAL, ewNoWait, E);
end;

var HamkorY: Integer;

// hamkor paneli (oynali panel: boshqa oynalar ostida qolib ketmasligi uchun)
procedure HamkorPanel(Page: TNewNotebookPage; X, Y, W: Integer);
var P: TPanel; B: TBevel; Img: TBitmapImage; L1, L3, L4: TNewStaticText; TX: Integer;
begin
  P := TPanel.Create(WizardForm);
  P.Parent := Page;
  P.SetBounds(X, Y, W, ScaleY(60));
  P.BevelOuter := bvNone;
  P.Color := clWindow;
  B := TBevel.Create(WizardForm);
  B.Parent := P;
  B.Shape := bsFrame;
  B.SetBounds(0, 0, P.Width, P.Height);
  Img := TBitmapImage.Create(WizardForm);
  Img.Parent := P;
  Img.Bitmap.LoadFromFile(ExpandConstant('{tmp}\hisobchi.bmp'));
  Img.Stretch := True;
  Img.SetBounds(ScaleX(10), ScaleY(9), ScaleX(92), ScaleY(42));
  Img.Cursor := crHand;
  Img.OnClick := @HamkorClick;
  TX := ScaleX(114);
  L1 := TNewStaticText.Create(WizardForm);
  L1.Parent := P;
  L1.Caption := CustomMessage('HamkorLabel');
  L1.Font.Size := 7;
  L1.Font.Color := clGray;
  L1.Left := TX; L1.Top := ScaleY(7);
  L3 := TNewStaticText.Create(WizardForm);
  L3.Parent := P;
  L3.Caption := CustomMessage('HamkorText');
  L3.Left := TX; L3.Top := ScaleY(21);
  L4 := TNewStaticText.Create(WizardForm);
  L4.Parent := P;
  L4.Caption := 'www.thehisobchi.uz';
  L4.Font.Style := [fsUnderline];
  L4.Font.Color := $306A69;
  L4.Cursor := crHand;
  L4.OnClick := @HamkorClick;
  L4.Left := TX; L4.Top := ScaleY(38);
end;

procedure OrdoSaytClick(Sender: TObject);
var E: Integer;
begin
  ShellExec('open', 'https://www.ordooffice.uz', '', '', SW_SHOWNORMAL, ewNoWait, E);
end;

procedure InitializeWizard;
var S1, S2: TNewStaticText;
begin
  ExtractTemporaryFile('hisobchi.bmp');
  // vazifalar sahifasining pastida: dastur sayti
  S1 := TNewStaticText.Create(WizardForm);
  S1.Parent := WizardForm.SelectTasksPage;
  S1.Caption := CustomMessage('SiteLabel') + ' ';
  S1.Font.Color := clGray;
  S1.Left := WizardForm.TasksList.Left;
  S1.Top := WizardForm.SelectTasksPage.Height - ScaleY(22);
  S2 := TNewStaticText.Create(WizardForm);
  S2.Parent := WizardForm.SelectTasksPage;
  S2.Caption := 'www.ordooffice.uz';
  S2.Font.Style := [fsUnderline];
  S2.Font.Color := $EB6325;
  S2.Cursor := crHand;
  S2.OnClick := @OrdoSaytClick;
  S2.Left := S1.Left + S1.Width;
  S2.Top := S1.Top;
  if WizardForm.TasksList.Top + WizardForm.TasksList.Height > S1.Top - ScaleY(6) then
    WizardForm.TasksList.Height := S1.Top - ScaleY(6) - WizardForm.TasksList.Top;
  // oxirgi sahifa
  HamkorY := WizardForm.FinishedPage.Height - ScaleY(70);
  HamkorPanel(WizardForm.FinishedPage, WizardForm.FinishedLabel.Left, HamkorY, WizardForm.FinishedLabel.Width);
  // o'rnatish jarayoni sahifasi
  HamkorPanel(WizardForm.InstallingPage, WizardForm.ProgressGauge.Left,
    WizardForm.InstallingPage.Height - ScaleY(66), WizardForm.ProgressGauge.Width);
end;

// RunList (oyna) rasm va ramkani yopib qo'ymasligi uchun uni qisqartiramiz
procedure CurPageChanged(CurPageID: Integer);
begin
  if (CurPageID = wpFinished) and (WizardForm.RunList.Top + WizardForm.RunList.Height > HamkorY) then
    WizardForm.RunList.Height := HamkorY - WizardForm.RunList.Top - ScaleY(6);
end;

// O'chirish: Windows'ning ruscha "Da/Net" oynasi o'rniga o'zbekcha tasdiq.
// O'rnatishdan keyin o'chirish buyrug'iga /SILENT /ORDOSORA qo'shiladi, tasdiqni o'zimiz so'raymiz.
procedure CurStepChanged(CurStep: TSetupStep);
var K, U: String;
begin
  if CurStep = ssPostInstall then
  begin
    K := 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{70C6A8D1-2B36-4587-AC7D-22C2676613ED}_is1';
    if RegQueryStringValue(HKCU, K, 'UninstallString', U) and (Pos('/ORDOSORA', U) = 0) then
      RegWriteStringValue(HKCU, K, 'UninstallString', U + ' /SILENT /ORDOSORA');
  end;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var RC: Integer;
begin
  // pastki panel yordamchisi (oynasiz) fayllarni band qilmasin
  Exec(ExpandConstant('{sys}\taskkill.exe'), '/F /IM OrdoOfficeStart.exe', '', SW_HIDE, ewWaitUntilTerminated, RC);
  Result := '';
end;

function InitializeUninstall: Boolean;
var RC: Integer;
begin
  Result := True;
  if Pos('/ORDOSORA', Uppercase(GetCmdTail)) > 0 then
    Result := TaskDialogMsgBox(CustomMessage('UnAsk'),
      CustomMessage('UnText1') + #13#10#13#10 + CustomMessage('UnText2'),
      mbConfirmation, MB_YESNO, [CustomMessage('UnYes'), CustomMessage('UnNo')], 0) = IDYES;
  if Result then
    Exec(ExpandConstant('{sys}\taskkill.exe'), '/F /IM OrdoOfficeStart.exe', '', SW_HIDE, ewWaitUntilTerminated, RC);
end;
