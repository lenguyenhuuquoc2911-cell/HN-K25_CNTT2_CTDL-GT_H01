from hang_doi import LinkedQueue


def tao_hang(*ds_ma_tiem):
    q = LinkedQueue()
    for ma_tiem in ds_ma_tiem:
        q.enqueue(ma_tiem)
    return q


def test_roi_hang_dau_giua_cuoi_va_trung():
    # Xoá node ở giữa
    q = tao_hang("VX-111", "VX-222", "VX-333")
    assert q.roi_hang("VX-222") is True
    assert q.to_list() == ["VX-111", "VX-333"]
    assert q.size() == 2

    # Xoá node ở đầu
    assert q.roi_hang("VX-111") is True
    assert q.to_list() == ["VX-333"]
    assert q.size() == 1
    assert q.head.value == "VX-333"
    assert q.tail.value == "VX-333"

    # Xoá node ở cuối rồi thêm phần tử mới để kiểm tra tail
    q2 = tao_hang("VX-111", "VX-222", "VX-333")
    assert q2.roi_hang("VX-333") is True
    assert q2.to_list() == ["VX-111", "VX-222"]
    assert q2.size() == 2
    assert q2.tail.value == "VX-222"
    q2.enqueue("VX-444")
    assert q2.to_list() == ["VX-111", "VX-222", "VX-444"]
    assert q2.size() == 3

    # Trùng mã: chỉ xoá lần xuất hiện đầu tiên
    q3 = tao_hang("VX-111", "VX-222", "VX-111")
    assert q3.roi_hang("VX-111") is True
    assert q3.to_list() == ["VX-222", "VX-111"]
    assert q3.size() == 2
    assert q3.tail.value == "VX-111"


def test_roi_hang_rong_mot_phan_tu_va_khong_co():
    # Hàng rỗng
    q_rong = tao_hang()
    assert q_rong.roi_hang("VX-111") is False
    assert q_rong.to_list() == []
    assert q_rong.size() == 0
    assert q_rong.head is None
    assert q_rong.tail is None

    # Hàng chỉ có 1 phần tử
    q_mot = tao_hang("VX-111")
    assert q_mot.roi_hang("VX-111") is True
    assert q_mot.to_list() == []
    assert q_mot.size() == 0
    assert q_mot.head is None
    assert q_mot.tail is None
    q_mot.enqueue("VX-222")
    assert q_mot.to_list() == ["VX-222"]
    assert q_mot.size() == 1
    assert q_mot.head is q_mot.tail

    # Không tìm thấy mã trong hàng
    q = tao_hang("VX-111", "VX-222")
    assert q.roi_hang("VX-999") is False
    assert q.to_list() == ["VX-111", "VX-222"]
    assert q.size() == 2
    assert q.head.value == "VX-111"
    assert q.tail.value == "VX-222"
