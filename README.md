# AWS Scalable DNS Lookup Project
**Öğrenci:** İsmet Berk Demiryürek
**No:** 271230020

## Proje Özeti
Bu proje, AWS üzerinde çalışan, ölçeklenebilir (Auto Scaling) ve yük dengeleme (ALB) özelliklerine sahip bir DNS sorgulama servisidir.

## Mimari
* **VPC:** 2 Public, 2 Private Subnet.
* **Backend:** Python Flask (Dockerize edilmiş).
* **Veritabanı:** MongoDB (Private Subnet).
* **Load Balancer:** Application Load Balancer (HTTP).

## Kurulum
Detaylar için [DEPLOYMENT-GUIDE.md](DEPLOYMENT-GUIDE.md) dosyasına bakınız.
