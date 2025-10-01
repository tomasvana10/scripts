#!/bin/bash

arg=${1:-"0"}

status=$(gsettings get org.gnome.settings-daemon.plugins.power sleep-inactive-ac-type)

readable_to_gsetting() {
  case "$1" in
    on) echo "suspend" ;;
    off) echo "nothing" ;;
    *) echo "0" ;;
  esac
}

if [ "$arg" = "get" ]; then
  echo "$status"
  exit 0
fi

if [ "$arg" != "0" ]; then
  if [[ "$status" == "'nothing'" && "$arg" == "off" ]]; then
    echo "Suspend already off"
    exit 1
  elif [[ "$status" == "'suspend'" && "$arg" == "on" ]]; then
    echo "Suspend already on"
    exit 1
  fi
  eval_status=$(readable_to_gsetting "$arg")
  if [ "$eval_status" = "0" ]; then
    echo "Invalid argument: $arg - provide either 'off' or 'on'"
    exit 1
  fi
else
  if [ "$status" == "'nothing'" ]; then
    eval_status="suspend"
  else
    eval_status="nothing"
  fi
fi

gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-ac-type "$eval_status"
gsettings set org.gnome.settings-daemon.plugins.power sleep-inactive-battery-type "$eval_status"

echo "Suspend set to '$eval_status'"
