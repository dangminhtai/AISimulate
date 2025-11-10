# 17 (19) 23 (24) 28
# trong ví dụ này con người đi trước với số 17
# số AI đi ở trong ngoặc

import random

temp_num = 0
human_count = 0
ai_count = 0

HUMAN_LIMIT = 4


with open('game_log.txt', 'w', encoding='utf-8') as f:
    def human_turn():
        global temp_num, human_count
        if human_count >= HUMAN_LIMIT:
            print("Hết thúc game!")
            return

        while True:
            human_turn = int(input('Nhập số của bạn: '))
            if human_turn > temp_num:
                human_count += 1
                temp_num = human_turn
                f.write(f'Human: {temp_num}\n')
                print('Đã ghi file cho Human')
                ai_turn()
            else:
                print('Try Again!')

    def ai_turn():
        global temp_num
        while True:
            ai_turn = random.randint(1, 100)
            if ai_turn > temp_num:
                temp_num = ai_turn
                f.write(f'AI: {temp_num}\n')
                print('Đang ghi file cho AI')
                human_turn()

    print('-------Human turn--------')
    human_turn()
