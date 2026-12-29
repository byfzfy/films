@echo off
title StudioCraft
cd /d "%~dp0..\.."
node studio\web\start.mjs
if errorlevel 1 pause
