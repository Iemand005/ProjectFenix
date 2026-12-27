@echo off
call "C:\Program Files\Microsoft Visual Studio\18\Community\Common7\Tools\VsDevCmd.bat" -arch=x64 -host_arch=x64
if errorlevel 1 exit /b 1
set VULKAN_SDK=C:\VulkanSDK\1.4.363.0
set PATH=C:\VulkanSDK\1.4.363.0\Bin;%PATH%
cmake --preset windows-msvc-clangd
if errorlevel 1 exit /b 1
cmake --build build/desktop-meta -- -k 0
exit /b %errorlevel%
