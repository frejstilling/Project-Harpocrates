# Project Harpocrates -Encrypted CV-portal - Write-up

## Introduction

This write-up is a part of an effort to present some home projects i have engaged in to further my learning in the area of IT and more specifically IT-security.

## Background

In this project I wanted to create an interesting way to share my CV as my education within IT-security had an upcoming period of 8 weeks of work integrated learning/internship.

In our excellent networking course we touched upon how URL fragments (i.e. everything after a "#"-sign) are handled, specifically that they are stripped away from the web request and stays locally in the browser. Later on in our cryptography course we touched upon online solutions where only encrypted data is uploaded and an a link that uses the URL fragment as a Pre-Shared Key (PSK) is generated to be shared with the recipient of the data. This is cool because the servers only sees the encrypted data and code in the client browser takes care of the decryption. So I set out to create a way to implement this.  

## Logic

I started by creating a python that takes a string and encrypts it using AES-256 encryption, making sure to use strong key-derivation with salting, in line with National Institute of Standards (NIST) recommendations. I then applied this script to html code of my CV (converted from markdown to html using pandoc). I then wrote html code with imbedded JavaScript (with the help of AI) that extracts the PSK from the URL fragment and extract the salt (the first 16 bytes) from the cipher text. The salt and PSK is then ran trough the same hashing as in the python code and the initialization vector (IV) and AES-key is extracted. Finally, the IV and AES-key are used to decrypt the ciphertext/html code. If successful, i.e. the result is valid html code, my CV is presented.

I then created a nginx/alpine docker container to host the website. I used NoIP to set up a dynamic DNS record pointing to my router IP and set up port forwarding to my home-servers static internal IP-address. I used a nginx proxy manager container in front of my web server container to handle and automate SSL-certificates from letsencrypt.

## Workflow and automation

After verifying that the set-up worked I soon noticed a problem: the workflow was really slow and tedious. After every change I had to preform the following steps:

Make a change in my markdown file (CV) -> run pandoc to convert to html -> copy the html code into a variable in my python code -> activate the cirtual environment -> run the encryption script -> copy the output and save it to a variable in my JavaScript in the index.html file -> rebuild and start my web-server container.

This made it tedious to make changes in my CV. To solve this problem i created a bash-script to automate the process. The script first runs pandoc to convert my cv.md file to html. I added logic to my python script that read the contents of the newly created cv.html file and used it as input for the encryption script. The cipher text output is then stored in an environment variable. I created an template of the indexpage with the cipher variable in the JavaScript code set to equal `place_holder`. The script then pipes the content of the template file to SED that substitutes "place_holder" for the cipher environment variable and writes the outputs to the index.html file. The script finally rebuilds and restarts the webserver container image.

This simplified the workflow to:

make change -> run build.sh -> enjoy life

## What I learnt

* A lot about encryption
* Python coding
* Bash scripting and automation
