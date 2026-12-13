from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong, ai_bo_phien_xong, ai_dem_luot, ai_tong_kwh
from do_hieu_nang import do_goi_het


def run():
    t = TramSac()
    for n in range(1, 8):
        t.xe_den(f"51K-{n:03}.00", "19" if n <= 5 else "20")
    assert [t.goi_xe() for _ in range(7)] == [
        f"51K-{n:03}.00" for n in [1, 2, 3, 6, 4, 5, 7]
    ]
    assert list(t.gan_day) == [f"51K-{n:03}.00" for n in [3, 6, 4, 5, 7]]
    assert t.goi_xe() is None and t.so_xe_cho() == (0, 0)
    t.xe_den("51k-001.00", "0")
    for pin in ("-1", "101", "a", "", "1.5"):
        try:
            t.xe_den("51K-002.00", pin)
        except ValueError as e:
            assert str(e) == "Pin phải là số nguyên từ 0 đến 100"
        else:
            assert False
    try:
        t.xe_den("51K-001.00", "100")
    except ValueError as e:
        assert str(e) == "Xe đã có trong hàng chờ"
    else:
        assert False
    assert t.roi_hang("51k-001.00") and not t.roi_hang("51K-001.00")
    assert [tien_sac(k) for k in [0, 10, 11, 30, 31, 35]] == [0, 35000, 39000, 115000, 119500, 137500]
    assert tien_sac(9, [(2, 5), (3, 10), (None, 20)]) == 120
    ds = [{"kwh": 1, "trang_thai": "xong"}, {"kwh": 2, "trang_thai": "xong"}, {"kwh": 3, "trang_thai": "dang_sac"}]
    assert ai_tong_kwh(ds) == 6
    assert ai_dem_luot(["B", "A", "B", "C", "A"]) == [("B", 2), ("A", 2), ("C", 1)]
    assert bo_phien_xong(ds) == [ds[2]] and len(ds) == 3
    assert ai_bo_phien_xong(ds.copy()) == [ds[1], ds[2]]
    assert bo_phien_xong([]) == []
    assert len(do_goi_het([0, 1, 100])) == 3
    print("Kiem tra bo sung: OK")


if __name__ == "__main__":
    run()
