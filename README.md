# qcoherent-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần) hai
số kết quả trong abstract [arXiv:2612.44811](https://arxiv.org/abs/2612.44811)
— *Entangled quasi-coherent fields from resonance fluorescence* (Wang, Zeng,
Xiu-Bin Liu, Wu, Li Liu, Hanqing Liu, Ni, Niu, Yuan; nộp 28/12/2026). Chỉ
đọc abstract chính thức; **không** tái lập thí nghiệm hay mô hình gốc.

## Abstract công bố gì

- Vướng víu giữa hai trường quasi-coherent từ huỳnh quang cộng hưởng
  antibunched của một chấm lượng tử đơn; giao thoa self-homodyne trễ tại
  quadrature cho hai đầu ra bổ sung phổ, mỗi đầu ra giữ coherence bậc một
  sống lâu và autocorrelation trễ 0 gần 1 ("near-unity", không số).
- Antibunching chéo cổng mạnh: `g_cross^(2)(0) = 0,080 ± 0,004`.
- Mô hình: concurrence của cặp photon postselected bằng bình phương mô-đun
  coherence bậc một của trường tới tại độ trễ giao thoa kế.
- Franson: `S = 2,54 ± 0,05` (CHSH postselected), khớp giá trị `2,54` dự
  đoán từ đo coherence độc lập.

Abstract không nêu: giá trị `g^(1)`/độ trễ/concurrence, tỉ lệ postselection
hay hiệu suất phát hiện, autocorrelation từng cổng, count rate, thời gian
coherence, thông số chấm lượng tử, hay sai số của giá trị dự đoán.

## Phát hiện kiểm chứng

1. **Antibunching chéo sâu nhưng không phải 0**: 0,080 cách mức không tương
   quan `g=1` đúng 230 sai số đã trích, nhưng cách 0 đúng 20 sai số trích —
   trùng hợp chéo bị nén `25/2 = 12,5×` (khoảng ±1 sai số trích:
   11,90–13,16×), sai số tương đối đúng 5%. Đây là nén mạnh, không phải
   loại trừ tuyệt đối.
2. **Tương phản cổng đơn/chéo không tính được từ abstract**: autocorrelation
   chỉ "near-unity". Đồ chơi: nếu auto = 0,90/0,95/0,99/1,00 thì tỉ lệ với
   0,080 là 11,25/11,875/12,375/12,5× — mọi con số tương phản chính xác đều
   cần số auto mà abstract không cho.
3. **S vượt cổ điển rõ, còn xa trần lượng tử**: 2,54 hơn bound cổ điển 2
   đúng 0,54 = 10,8 sai số trích, toàn khoảng [2,49; 2,59] nằm trên 2;
   nhưng chỉ đi được ~65,18% quãng tới trần Tsirelson `2√2 ≈ 2,828`
   (S/trần ≈ 89,80%), còn cách trần ~5,77 sai số trích.
4. **"Khớp dự đoán" chính xác tới mức làm tròn**: cả đo và dự đoán cùng hiện
   2,54 nên chênh thật < 0,01, tức < 1/5 sai số trích 0,05. Nhưng sai số của
   dự đoán và giá trị coherence đầu vào không được nêu, nên không kiểm
   được dự đoán độc lập tới đâu ngoài hai chữ số thập phân đã in.
5. **Nghịch đảo đồ chơi (abstract không nêu)**: nếu `S = 2√2·V` thì
   `V ≈ 0,8980 ± 0,0177`; nếu quan hệ hai qubit thuần `S = 2√(1+C²)` áp
   được thì `C ≈ 0,783` (khoảng S±0,05 cho C ∈ [0,742; 0,823]) và qua
   `C = |g^(1)|²` của mô hình, `|g^(1)(delay)| ≈ 0,885` ([0,861; 0,907]).
   Abstract không khẳng định hai quan hệ này cho trạng thái postselected
   thật — đây là thang tham chiếu, không phải số của bài báo.
6. **Postselected là điều kiện then chốt**: S là của cặp photon postselected,
   không tỉ lệ giữ lại/hiệu suất trong abstract, nên từ abstract alone
   không suy được vi phạm Bell không kẽ hở hay độ sáng nguồn dùng được.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/census.py
```

## English summary

Exact-arithmetic (`Fraction`) audit of the two result numbers in the
abstract of arXiv:2612.44811: cross-port antibunching
`g_cross^(2)(0) = 0.080 ± 0.004` sits 230 quoted errors below the
uncorrelated level 1 yet 20 above zero (12.5× coincidence suppression, 5%
relative error), while each port's autocorrelation is only "near-unity", so
no exact single/cross contrast follows; postselected CHSH `S = 2.54 ± 0.05`
exceeds the classical bound by 10.8 quoted errors but reaches only ~65.18%
of the way to the Tsirelson bound `2√2`, and its match to the predicted
2.54 is exact only to the printed two decimals (true gap < 0.01, prediction
uncertainty unstated). Toy inversions (not in the abstract) give visibility
≈ 0.898 and, under the pure two-qubit relation, concurrence ≈ 0.783 with
`|g^(1)(delay)| ≈ 0.885`. Abstract only; the experiment and model are not
reproduced.
