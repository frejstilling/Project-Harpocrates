#!/bin/bash

# convert the cv from md to html
pandoc -s --metadata title="DECRYPTED:" -o my_cv.html my_cv.md

# Installing rqurements
./venv/bin/pip install -r requirements.txt

# running encryption script
CIPHER=$(./venv/bin/python3 cv_encrypt.py)

# building index.html by injecting  PLACE_HOLDER
cat ./www/index.html.template | sed "s|PLACE_HOLDER|$CIPHER|g" > ./www/index.html

# Rebuilding docker image
docker build -t cv-portal .

# Stopping and removing old container
docker rm -f cv-webserver

# Restarting docker container
docker run -d \
  --memory="512m" \
  --name cv-webserver \
  --restart always \
  --network proxy-net \
  cv-portal
