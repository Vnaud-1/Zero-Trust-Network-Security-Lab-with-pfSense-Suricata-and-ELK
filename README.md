
# Zero Trust & Micro-Segmentation Lab

## 1. Giới thiệu

Đồ án mô phỏng **Zero Trust Architecture (ZTA)** kết hợp với **Micro-segmentation** trong môi trường mạng doanh nghiệp ảo hóa.  
Mục tiêu: giảm rủi ro tấn công nội bộ, ngăn chặn lateral movement và phát hiện sớm hành vi bất thường.

Hệ thống sử dụng:
- **pfSense Firewall**: kiểm soát truy cập giữa các VLAN.
- **Suricata IDS**: giám sát lưu lượng mạng, phát hiện hành vi bất thường.

Mô hình gồm các phân vùng mạng:
- Client (VLAN10)
- Web Server (VLAN20)
- Application Server (VLAN30)
- Database Server (VLAN40)
- Logging Server (VLAN50)

## 2. Cấu trúc repo

- `docs/` : báo cáo và sơ đồ hệ thống.
- `lab_scripts/` : script hướng dẫn triển khai pfSense, Suricata, và mô phỏng tấn công.
- `configs/` : config mẫu pfSense rules và Suricata rules.
- `data/` : log mẫu và PCAP từ lab.
- `scripts/` : phân tích log và tính toán metrics.

## 3. Hướng dẫn triển khai lab

### 3.1 Cài đặt pfSense
1. Tạo VM pfSense (2 vCPU, 4GB RAM).
2. Thêm interface cho từng VLAN: Client, Web, App, DB, Logging.
3. Áp dụng firewall rules theo **Zero Trust Policy** (default deny, allow only necessary).

### 3.2 Cài đặt Suricata
1. Triển khai Suricata trên Client VLAN.
2. Cấu hình rules theo thư mục `configs/suricata_rules/`.
3. Bật logging (`eve.json`, `alerts.log`).

### 3.3 Mô phỏng hành vi tấn công
- Sử dụng script `lab_scripts/simulate_attacks.sh` hoặc thực hiện thủ công:
  - Quét cổng, truy cập trái phép Web/App/DB/Logging.
  - Kiểm tra alert Suricata và deny log pfSense.

### 3.4 Thu thập và phân tích log
- Script `lab_scripts/collect_logs.sh` thu thập log.
- Script Python `scripts/analyze_logs.py` phân tích alert, đánh giá TTD, số kết nối bị chặn, scope of compromise.

## 4. Kết quả kỳ vọng

- Suricata phát hiện các hành vi bất thường từ máy Client bị xâm nhập.
- pfSense chặn kết nối trái phép giữa các phân vùng.
- Hệ thống giảm lateral movement so với mô hình truyền thống.

## 5. Tài liệu tham khảo

1. NIST SP 800-207 (2020): Zero Trust Architecture.
2. Kindervag, J. (2010). Build Security Into Your Network’s DNA: The Zero Trust Network Architecture.
3. Cisco Systems (2021). Zero Trust Architecture and Micro-segmentation.
4. VMware (2023). NSX-T Data Center Micro-segmentation Guide.
5. Illumio (2022). Zero Trust Segmentation: Contain Attacks and Limit Lateral Movement.
6. SANS Institute (2020). Making Sense of Zero Trust.
7. pfSense Documentation (Netgate, 2023).
8. Suricata User Guide (OISF, 2023).
