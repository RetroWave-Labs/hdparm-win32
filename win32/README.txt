Extract the files into one directory and open a command prompt there.
Run hdparm --list to find the device names available on this computer.
Check the model and serial number with -I before changing any settings.

Windows NT 4.0 and later
------------------------
Run hdparm.exe as an administrator. The executable uses the Windows system
DLLs KERNEL32.DLL and MSVCRT.DLL. MinGW runtime libraries are linked in.

    hdparm --list
    hdparm -I /dev/sda
    hdparm -g /dev/sda
    hdparm -T -t /dev/sda

Here /dev/sda refers to \\.\PhysicalDrive0. Replace it with the disk you
want to inspect. Available commands depend on the controller driver.

Windows 98, 98 SE and ME
------------------------
Keep the optional HDPARM.VXD next to hdparm.exe for IOS disk access.
hdparm loads it on demand.

    hdparm --list
    hdparm -I ios:0
    hdparm -g ios:0
    hdparm -T -t ios:0

Use the IOS index shown for your disk. The first device can be a floppy.
IOS sector reads use the capacity reported by the Windows driver, which
can be smaller than the capacity reported by ATA IDENTIFY. The experimental
VxD supports 28-bit ATA commands on compatible IDE disks.

If installed, SMARTVSD and ASPI expose separate smart: and aspi: devices.
Their device numbers are independent of IOS numbering.

Benchmarks and help
-------------------
-T measures copies from a block held in application RAM.
-t measures sequential device reads. Both rates are in MiB/s.
Use hdparm -h for options and --verbose for driver diagnostics.
Some commands change drive settings or erase data.

Source code and licenses
------------------------
https://github.com/RetroWave-Labs/hdparm-win32
The GitHub release includes source archives for the corresponding build.
HDPARM.VXD uses DDB glue adapted from ages2001/WINSIMD.
See LICENSE.TXT for the hdparm, Windows port and VxD license terms.
