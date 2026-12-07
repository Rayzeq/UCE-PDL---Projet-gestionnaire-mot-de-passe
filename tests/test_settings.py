from model import settings


def test_auto_lock_default_when_missing():
    enabled, minutes = settings.load_auto_lock()
    assert enabled is True
    assert minutes == 5


def test_save_and_load_auto_lock():
    settings.save_auto_lock(False, 30)
    assert settings.load_auto_lock() == (False, 30)


def test_auto_lock_delay_is_clamped():
    settings.save_auto_lock(True, 0)
    assert settings.load_auto_lock() == (True, 1)

    settings.save_auto_lock(True, 999)
    assert settings.load_auto_lock() == (True, 240)
