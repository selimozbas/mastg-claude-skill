# MASTG-TECH-0128: Performing a Backup and Restore of App Data

- **platform:** android

## Using the Backup Manager (via [MASTG-TOOL-0004: adb](../../tools/android/MASTG-TOOL-0004.md) shell)

Run [Backup Manager (`adb shell bmgr`)](https://developer.android.com/identity/data/testingbackup#TestingBackup)

**`mastg-android-backup-bmgr.sh`**

```bash
#!/bin/bash

# Default package name
if [ -z "$1" ]; then
    echo "No package name provided. Usage: $0 <package_name>"
    exit 1

else
    package_name="$1"
fi

# Script from https://developer.android.com/identity/data/testingbackup
# Initialize and create a backup
adb shell bmgr enable true
adb shell bmgr transport com.android.localtransport/.LocalTransport | grep -q "Selected transport" || (echo "Error: error selecting local transport"; exit 1)
adb shell settings put secure backup_local_transport_parameters 'is_encrypted=true'
adb shell bmgr backupnow "$package_name" | grep -F "Package $package_name with result: Success" || (echo "Backup failed"; exit 1)

# Uninstall and reinstall the app to clear the data and trigger a restore
apk_path_list=$(adb shell pm path "$package_name")
OIFS=$IFS
IFS=$'\n'
apk_number=0
for apk_line in $apk_path_list
do
    (( ++apk_number ))
    apk_path=${apk_line:8:1000}
    adb pull "$apk_path" "myapk${apk_number}.apk"
done
IFS=$OIFS
adb shell pm uninstall --user 0 "$package_name"
apks=$(seq -f 'myapk%.f.apk' 1 $apk_number)
adb install-multiple -t --user 0 $apks

# Clean up
adb shell bmgr transport com.google.android.gms/.backup.BackupTransportService
rm $apks

echo "Done"
```

When using the cloud transport variant, each app's backup is managed and stored independently in the user's Google Drive. In our case, we're interested in the local transport variant, where `bmgr` stores each app's backup data in a separate `.ab` file within the `/data/data/com.android.localtransport/files/` directory on the device. To extract the file, run:

```sh
adb root
adb pull /data/data/com.android.localtransport/files/1/_full/org.owasp.mastestapp org.owasp.mastestapp.ab
tar xvf org.owasp.mastestapp.ab
```

The extracted backup directory (`apps/`) is stored in the current working directory. For instructions on how to inspect it, see [MASTG-TECH-0127: Inspecting an App's Backup Data](MASTG-TECH-0127.md).

## Using [MASTG-TOOL-0004: adb](../../tools/android/MASTG-TOOL-0004.md) Backup

!!! warning
    `adb backup` is [restricted since Android 12](https://developer.android.com/about/versions/12/behavior-changes-12#adb-backup-restrictions) and requires `android:debuggable=true` in the AndroidManifest.xml.

You can run `adb backup` to back up the app data. Approve the backup from your device by selecting the _Back up my data_ option. After the backup process is finished, the file _.ab_ will be in your working directory.

**`mastg-android-backup-adb.sh`**

```bash
#!/bin/bash

# Default package name
if [ -z "$1" ]; then
    echo "No package name provided. Usage: $0 <package_name>"
    exit 1

else
    package_name="$1"
fi

adb backup -apk -nosystem $package_name
tail -c +25 backup.ab | python3 -c "import zlib,sys;sys.stdout.buffer.write(zlib.decompress(sys.stdin.buffer.read()))" > backup.tar
tar xvf backup.tar

echo "Done, extracted as apps/ to current directory"
```

The extracted backup directory (`apps/`) is stored in the current working directory. For instructions on how to inspect it, see [MASTG-TECH-0127: Inspecting an App's Backup Data](MASTG-TECH-0127.md).

**Note:** The behavior might differ between an emulator and a physical device.

## Using Android Backup Extractor

You can use [Android Backup Extractor](https://github.com/nelenkov/android-backup-extractor) to extract the backup data. For more information, refer to its GitHub repo.
