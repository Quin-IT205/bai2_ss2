print('---BLOOD DONOR SCREENING SYSTEM ---');
donor_age = int(input('Enter donors age: '));
donor_weight = float(input('Enter donors weight (kg): '));

# Hệ thống kiểm tra điều kiện

if donor_age >= 18 and donor_weight >= 50:
    print('Result: ELIGIBLE. Please proceed to the blood donation room.');
else:
    print('Result: NOT ELIGIBLE. Thank you for your interest.');


# toán tử logic được dùng sai trong bài trên là toán tử "or".
# sự khác biệt giữa and và or:
# and: bắt buộc phải thỏa mãn điều kiện của tất cả yêu cầu
# or: ít nhất một trong tất cả thỏa mãn yêu cầu là được