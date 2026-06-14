#!/bin/bash

mysqldump -u root -p droneroute > droneroute_backup.sql

echo "Backup Completed"