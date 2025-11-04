for i in range(1, 31):
    if i % 3 == 0:
        if i % 5 == 0:
            continue  # 5의 배수는 건너뜀
        print(i)
