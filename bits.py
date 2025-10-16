
val = 0xCAFE
last4 = val & 0xF         
count = 0
if last4 & 1: count += 1
if last4 & 2: count += 1
if last4 & 4: count += 1
if last4 & 8: count += 1
at_least_three_on = (count >= 3)
print("1️⃣ At least 3 of last 4 bits ON:", at_least_three_on)
reversed_val = ((val & 0xFF) << 8) | ((val >> 8) & 0xFF)
print("2️⃣ Reversed byte order: 0x%X" % reversed_val)
rotated_val = ((val << 4) | (val >> 12)) & 0xFFFF
print("3️⃣ Rotated 4 bits: 0x%X" % rotated_val)