
total_revenue = 0
total_invoices = 0
large_invoices = 0

while True:
    
    invoice_value = int(input("Nhập giá trị hóa đơn: "))

    total_revenue += invoice_value

    total_invoices += 1

    if invoice_value >= 1000000:
        large_invoices += 1

    choice = input("Nhấn K hoặc k để dừng, phím khác để tiếp tục: ")

    if choice == "K" or choice == "k":
        break

if total_invoices > 0:
    large_invoice_rate = (large_invoices / total_invoices) * 100
else:
    large_invoice_rate = 0

print("\n===== BÁO CÁO TỔNG KẾT =====")
print(f"Tổng doanh thu: {total_revenue:,.0f} VND")
print(f"Tổng số hóa đơn: {total_invoices}")
print(f"Tỷ lệ hóa đơn lớn: {large_invoice_rate:.2f}%")