def hitung_total(daftar_belanja):
    total = 0
    for item in daftar_belanja:
        total += item['subtotal']
    return total

def hitung_diskon(total_belanja):
    if total_belanja >= 500000:
        return total_belanja * 0.1
    elif total_belanja >= 250000:
        return total_belanja * 0.05
    else:
        return 0