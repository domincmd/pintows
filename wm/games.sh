#!/bin/sh

game="$1"

if [ "$game" = "cockclicker" ]; then
    python /home/tony/pintows/programs/cockclicker/index.py &
fi

echo "$game"

if [ "$game" = "pint" ]; then
    python /home/tony/pintows/programs/pint/index.py &
fi
