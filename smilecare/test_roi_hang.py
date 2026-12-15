"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("HS-111")
    q.enqueue("HS-222")
    q.enqueue("HS-333")
    assert q.roi_hang("HS-333") is True
    q.enqueue("HS-444")
    assert q.to_list() == ["HS-111", "HS-222", "HS-444"]
    assert q.size() == 3


def test_roi_benh_nhan_dau_hang():
    q = LinkedQueue()
    q.enqueue("HS-111")
    q.enqueue("HS-222")
    assert q.roi_hang("HS-111") is True
    assert q.to_list() == ["HS-222"]
    assert q.dequeue() == "HS-222"
