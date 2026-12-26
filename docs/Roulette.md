# Pack Roulette

Bàn cò quay vật lý (không dùng GUI). Module hiển thị các model bằng ItemDisplay gửi qua packet.

- Nguồn: `source/roulette/make_roulette.py` sinh `parts/Roulette/`, `source/roulette/layout.json` và bản xem trước.
- Vật phẩm gốc `paper`, `custom_model_data` 7401–7412 (1.20.5 → 26.3).
- Hợp đồng toạ độ, ô cược, scale và timeline: [`source/roulette/layout.json`](../source/roulette/layout.json).

| Model | custom_model_data |
|---|---|
| table_bet, table_bowl, wheel, ball | 7401–7404 |
| chip1..chip5 | 7405–7409 |
| marker, dolly, table_bowl_win | 7410–7412 |
