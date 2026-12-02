// OrdoOffice ishga tushirgich (MPL-2.0).
// OrdoOffice.exe ni ochadi va har bir oynaga turiga qarab alohida Windows guruhi beradi:
// hujjat -> OrdoOffice.Docs, jadval -> OrdoOffice.Sheets, taqdimot -> OrdoOffice.Slides.
// Shunda pastki panelda OrdoDocs, OrdoSheets va OrdoSlides alohida, o'z ikonasi bilan turadi.
// C# 5 (csc.exe, .NET Framework 4) bilan yig'iladi.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Threading;
using System.Reflection;

[assembly: AssemblyTitle("OrdoOffice")]
[assembly: AssemblyDescription("OrdoOffice")]
[assembly: AssemblyProduct("OrdoOffice")]
[assembly: AssemblyCompany("Ordo")]
[assembly: AssemblyCopyright("Ordo, MPL-2.0")]
[assembly: AssemblyVersion("2.6.0.0")]
[assembly: AssemblyFileVersion("2.6.0.0")]

static class OrdoStart
{
    [StructLayout(LayoutKind.Sequential, Pack = 4)]
    struct PROPERTYKEY { public Guid fmtid; public uint pid; }

    [StructLayout(LayoutKind.Explicit)]
    struct PROPVARIANT { [FieldOffset(0)] public ushort vt; [FieldOffset(8)] public IntPtr p; }

    [ComImport, Guid("886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
    interface IPropertyStore
    {
        int GetCount(out uint c);
        int GetAt(uint i, out PROPERTYKEY k);
        int GetValue(ref PROPERTYKEY k, out PROPVARIANT v);
        int SetValue(ref PROPERTYKEY k, ref PROPVARIANT v);
        int Commit();
    }

    delegate bool EnumProc(IntPtr h, IntPtr l);
    [DllImport("shell32.dll")] static extern int SHGetPropertyStoreForWindow(IntPtr h, ref Guid riid, [MarshalAs(UnmanagedType.Interface)] out IPropertyStore ps);
    [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc f, IntPtr l);
    [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll")] static extern bool IsWindow(IntPtr h);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);

    static readonly Guid FMT = new Guid("9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3");
    static readonly Dictionary<IntPtr, string> Done = new Dictionary<IntPtr, string>();
    static string Dir;

    static void Set(IPropertyStore ps, uint pid, string val)
    {
        PROPERTYKEY k = new PROPERTYKEY(); k.fmtid = FMT; k.pid = pid;
        PROPVARIANT v = new PROPVARIANT(); v.vt = 31; v.p = Marshal.StringToCoTaskMemUni(val);
        ps.SetValue(ref k, ref v);
        Marshal.FreeCoTaskMem(v.p);
    }

    // oyna sarlavhasi: "Fayl.odt - OrdoOffice - Ofis paketi"
    static string Kind(string title)
    {
        int i = title.IndexOf(" - OrdoOffice", StringComparison.Ordinal);
        if (i <= 0) return "OrdoOffice";
        string ext = Path.GetExtension(title.Substring(0, i)).ToLowerInvariant();
        switch (ext)
        {
            case ".ods": case ".ots": case ".xls": case ".xlsx": case ".xlsm": case ".xltx": case ".csv": case ".fods":
                return "OrdoOffice.Sheets";
            case ".odp": case ".otp": case ".ppt": case ".pptx": case ".pps": case ".ppsx": case ".potx": case ".fodp":
                return "OrdoOffice.Slides";
            case "":
                return "OrdoOffice";
            default:
                return "OrdoOffice.Docs";
        }
    }

    static void Apply(IntPtr h, string id)
    {
        string ico, name;
        if (id == "OrdoOffice.Docs") { ico = "ordo-docs.ico"; name = "OrdoDocs"; }
        else if (id == "OrdoOffice.Sheets") { ico = "ordo-sheets.ico"; name = "OrdoSheets"; }
        else if (id == "OrdoOffice.Slides") { ico = "ordo-slides.ico"; name = "OrdoSlides"; }
        else { ico = null; name = "OrdoOffice"; }
        Guid iid = typeof(IPropertyStore).GUID;
        IPropertyStore ps;
        if (SHGetPropertyStoreForWindow(h, ref iid, out ps) != 0 || ps == null) return;
        try
        {
            Set(ps, 5, id);                                                  // AppUserModel.ID
            Set(ps, 2, "\"" + Path.Combine(Dir, "OrdoOfficeStart.exe") + "\""); // RelaunchCommand
            Set(ps, 4, name);                                                // RelaunchDisplayNameResource
            Set(ps, 3, ico != null ? Path.Combine(Dir, ico) : Path.Combine(Dir, "OrdoOffice.exe") + ",0"); // RelaunchIconResource
            ps.Commit();
        }
        finally { Marshal.ReleaseComObject(ps); }
    }

    static int Scan()
    {
        Process[] procs = Process.GetProcessesByName("OrdoOffice");
        List<uint> pids = new List<uint>();
        foreach (Process p in procs) { pids.Add((uint)p.Id); p.Dispose(); }
        if (pids.Count == 0) return 0;
        EnumWindows(delegate (IntPtr h, IntPtr l)
        {
            uint pid; GetWindowThreadProcessId(h, out pid);
            if (!pids.Contains(pid) || !IsWindowVisible(h)) return true;
            StringBuilder sb = new StringBuilder(512);
            GetWindowText(h, sb, 512);
            string t = sb.ToString();
            if (t.Length == 0 || t.IndexOf("OrdoOffice", StringComparison.Ordinal) < 0) return true;
            string id = Kind(t), old;
            if (!Done.TryGetValue(h, out old) || old != id) { Apply(h, id); Done[h] = id; }
            return true;
        }, IntPtr.Zero);
        List<IntPtr> gone = new List<IntPtr>();
        foreach (IntPtr h in Done.Keys) if (!IsWindow(h)) gone.Add(h);
        foreach (IntPtr h in gone) Done.Remove(h);
        return pids.Count;
    }

    [STAThread]
    static void Main(string[] args)
    {
        Dir = AppDomain.CurrentDomain.BaseDirectory;
        StringBuilder a = new StringBuilder();
        foreach (string s in args) { if (a.Length > 0) a.Append(' '); a.Append('"').Append(s.Replace("\"", "")).Append('"'); }
        try
        {
            ProcessStartInfo si = new ProcessStartInfo(Path.Combine(Dir, "OrdoOffice.exe"), a.ToString());
            si.WorkingDirectory = Dir; si.UseShellExecute = false;
            Process.Start(si);
        }
        catch { }

        bool first;
        using (Mutex m = new Mutex(true, "Local\\OrdoOffice.Panel", out first))
        {
            if (!first) return;   // boshqa nusxa allaqachon kuzatyapti
            DateTime start = DateTime.Now, lastSeen = DateTime.Now;
            while (true)
            {
                int n = 0;
                try { n = Scan(); } catch { }
                if (n > 0) lastSeen = DateTime.Now;
                else if ((DateTime.Now - start).TotalSeconds > 60 && (DateTime.Now - lastSeen).TotalSeconds > 15) break;
                Thread.Sleep(700);
            }
        }
    }
}
