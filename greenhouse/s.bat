@ECHO OFF
chcp 1251 > nul
SET PATH=C:\Windows\System32;D:\PostgreSQL\bin
SET PGCLIENTENCODING=WIN1251
psql.exe -q -c "\pset null ''" -c "\pset pager off" -f %1 -d postgresql://postgres:pg123@localhost:5432/greenhouse -o "%2"