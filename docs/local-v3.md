# Local Lugormod v3 on Windows

The player PK3 contains cgame and UI. Online play uses the remote game rules.
Local DevMap needs a trusted, architecture-matched game module built from the separate Lugormod-v3 checkout.
The shared files in codemp/game are still used by the client for prediction and vehicles.

From the client repository, with the server checkout beside it, use a fresh staging directory.

    cmake -S ../Lugormod-v3 -B ../v3-build -A x64
    cmake --build ../v3-build --config Release --target GameLibrary
    python scripts/builds/package_local_v3.py ../v3-build/Release/jampgamex64.dll ../stage/GameData/lugormod

For 32-bit use Win32, a separate build directory and jampgamex86.dll.
Copy the server checkout's resources/GameData/lugormod contents into the staged lugormod folder.
Keep server data isolated from production. Use a clean player install with the matching client PK3 and stock assets.

    lugormodjk.x86_64.exe +set fs_game lugormod +set net_ip 127.0.0.1 +set sv_pure 0 +devmap mp/ffa3

Check the log for successful legacy module loading, Lugormod v3 and a local player in status.
The optional pack is separate from the client update. Old loose DLLs and previous player packs in existing installs are not removed automatically.
