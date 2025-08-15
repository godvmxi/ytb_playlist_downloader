#!/bin/bash
working_dir=$(dirname "$0")
echo "Working directory: $working_dir"
CUR_LOG_FILE="/var/log/ytl_monitor/current.log"
LOG_FILE="/var/log/ytl_monitor/`date "+%Y-%m-%d-%H-%M-%S"`.log"
echo "Log file: $LOG_FILE"
pushd $working_dir
pwd
> ${CUR_LOG_FILE}
echo -e "   \nStarting sync_music.py...\n" > ${CUR_LOG_FILE}
echo `whoami` >> ${CUR_LOG_FILE}
date >> ${CUR_LOG_FILE}
source .venv/bin/activate
python3 ./sync_music.py >> ${CUR_LOG_FILE} 2>&1
cp -rfv ${CUR_LOG_FILE} ${LOG_FILE} 
popd