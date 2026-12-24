# Web Tours (version Linux de l'application fournie sous Windows)
# L'archive d'origine contient Apache Windows (httpd.exe) + Perl CGI : elle ne peut
# pas tourner telle quelle sous Linux. On la porte donc sur l'image Apache officielle
# avec Perl + CGI.pm, en gardant a l'identique les scripts CGI, les pages HTML,
# les images et les mini-applications Java (applets datées, obsolètes dans les
# navigateurs modernes : les champs de date restent saisissables manuellement).
FROM httpd:2.4-bookworm

RUN apt-get update \
 && apt-get install -y --no-install-recommends perl libcgi-pm-perl \
 && rm -rf /var/lib/apt/lists/*

COPY docker/webtours/httpd-webtours.conf /usr/local/apache2/conf/httpd.conf
COPY app/htdocs/ /usr/local/apache2/htdocs/
COPY app/cgi-bin/ /usr/local/apache2/cgi-bin/

# Les scripts CGI ecrivent les comptes dans cgi-bin/MTData (cree au 1er lancement).
RUN sed -i 's|^#!perl.*|#!/usr/bin/perl|' /usr/local/apache2/cgi-bin/*.pl \
 && chmod -R a+rx /usr/local/apache2/cgi-bin \
 && chmod -R a+rX /usr/local/apache2/htdocs \
 && mkdir -p /usr/local/apache2/cgi-bin/MTData \
 && chmod 777 /usr/local/apache2/cgi-bin/MTData

EXPOSE 1080
CMD ["httpd-foreground"]
