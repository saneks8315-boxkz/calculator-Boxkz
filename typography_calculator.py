def get_margin():
    options = [0.2, 0.3, 0.5]
    print("Выберите маржу фирмы:")
    for i, opt in enumerate(options, 1):
        print(f"{i}. {int(opt*100)}%")
    print(f"{len(options)+1}. Ввести вручную")
    choice = int(input("Ваш выбор: "))
    if choice in range(1, len(options)+1):
        return options[choice-1]
    else:
        manual = float(input("Введите маржу (%) вручную: "))
        return manual / 100

def calculate_price(base_sum, tirazh, vat=0.16):
    margin = get_margin()
    final_sum = (base_sum * (1 + margin)) * (1 + vat)
    price_per_item = final_sum / tirazh
    return final_sum, price_per_item

if __name__ == "__main__":
    base_sum = 79738.48  # примерная себестоимость из расчёта коробки
    tirazh = 1000
    final, per_item = calculate_price(base_sum, tirazh)
    print(f"Итоговая сумма: {final:.2f} тг")
    print(f"Цена за 1 экз: {per_item:.2f} тг")
