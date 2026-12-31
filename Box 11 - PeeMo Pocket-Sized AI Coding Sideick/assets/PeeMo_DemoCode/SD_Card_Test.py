# SD card test for Pico 2 - works with CircuitPython's auto-mounted /sd
import time
import os
import board
import storage

MOUNT_POINT = "/sd"
TEST_FILE = MOUNT_POINT + "/sdtest.txt"
SPEED_FILE = MOUNT_POINT + "/speed.bin"


def header(text):
    print("\n=== " + text + " ===")


def is_mounted(path):
    # A mounted card is a separate filesystem, so its stats differ from CIRCUITPY's
    try:
        return os.statvfs(path) != os.statvfs("/")
    except OSError:
        return False


# 1. Mount check
header("Mount check")
if is_mounted(MOUNT_POINT):
    print("Card already auto-mounted at", MOUNT_POINT, "by CircuitPython")
else:
    print("Not auto-mounted - trying manual init")
    import busio
    import digitalio
    import sdcardio

    try:
        det = digitalio.DigitalInOut(board.SD_CARD_DETECT)
        det.pull = digitalio.Pull.UP
        print("DET raw value:", det.value, "(usually False = card present)")
    except ValueError:
        print("DET pin is claimed by the core - skipping")

    try:
        spi = busio.SPI(board.SD_SCK, MOSI=board.SD_MOSI, MISO=board.SD_MISO)
        sd = sdcardio.SDCard(spi, board.SD_CS, baudrate=8_000_000)
        storage.mount(storage.VfsFat(sd), MOUNT_POINT)
        print("Manually mounted at", MOUNT_POINT)
    except (OSError, ValueError) as e:
        print("Manual init FAILED:", e)
        print("Check that the card is inserted and formatted FAT32.")
        raise SystemExit

# 2. Capacity
header("Capacity")
st = os.statvfs(MOUNT_POINT)
print("Total: %.2f MB" % (st[1] * st[2] / 1048576))
print("Free:  %.2f MB" % (st[1] * st[3] / 1048576))

# 3. Directory listing
header("Root directory")
entries = os.listdir(MOUNT_POINT)
for name in entries:
    try:
        print("  %-30s %d bytes" % (name, os.stat(MOUNT_POINT + "/" + name)[6]))
    except OSError:
        print("  " + name)
if not entries:
    print("  (empty)")

# 4. Write / read-back test
header("Write / read-back test")
expected = "".join("Line %d - Pico 2 SD test\n" % i for i in range(20))
with open(TEST_FILE, "w") as f:
    f.write(expected)
with open(TEST_FILE, "r") as f:
    data = f.read()
print("Read-back", "PASS" if data == expected else "FAIL")

# 5. Speed test
header("Speed test (64 KB)")
chunk = bytes(range(256)) * 16
chunks = 16
size_kb = len(chunk) * chunks / 1024

t0 = time.monotonic_ns()
with open(SPEED_FILE, "wb") as f:
    for _ in range(chunks):
        f.write(chunk)
t_write = (time.monotonic_ns() - t0) / 1e9

ok = True
t0 = time.monotonic_ns()
with open(SPEED_FILE, "rb") as f:
    for _ in range(chunks):
        if f.read(len(chunk)) != chunk:
            ok = False
t_read = (time.monotonic_ns() - t0) / 1e9

print("Write: %.1f KB/s" % (size_kb / t_write))
print("Read:  %.1f KB/s" % (size_kb / t_read))
print("Binary verify:", "PASS" if ok else "FAIL")

# 6. Cleanup (leave the card mounted - the core owns it)
header("Cleanup")
os.remove(TEST_FILE)
os.remove(SPEED_FILE)
print("Test files removed")

header("Done")