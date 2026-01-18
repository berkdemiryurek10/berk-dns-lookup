# Deployment Adımları
1. **VPC:** infrastructure/01-vpc-setup.sh referans alınarak VPC kuruldu.
2. **MongoDB:** Private subnet'te EC2 üzerine Docker ile kuruldu.
3. **Web App:** Public subnet'te Auto Scaling Group içine deploy edildi.
4. **ALB:** Trafiği dağıtmak için yapılandırıldı.
