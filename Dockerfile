FROM nginx:alpine

# Deleting default indexpage
RUN rm -rf /usr/share/nginx/html/*

# copying my html file to be hosted
COPY ./www /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

# http/s ports needs to be exposed
EXPOSE 80 443
