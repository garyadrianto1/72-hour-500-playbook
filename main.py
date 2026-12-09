import os

ENTRY = "Restaurants with PDF menus: 4 x $125 = $500, PayPal after approval, $0 start.\nH0-5 Google Maps \"[cuisine] [neighborhood]\": list 40 restaurants rated 4.2+ whose Menu link opens a .pdf. Pain: the PDF is unreadable on phones, so diners bounce.\nH5-12 Build the proof piece with your AI assistant: a mobile menu page on Netlify Drop (tap-to-call, prices, photos) plus a printable table QR.\nH12-30 DM/email each owner: \"Hi [name], [restaurant]'s Maps menu is a PDF that breaks on phones. I rebuilt it as a thumb-friendly page with a QR for tables: [demo link]. $125 by PayPal, due once the page passes your check.\"\nH30-66 Turn every buyer's PDF into their page, hand over the QR file, invoice on approval.\nFallback: under 2 replies by H30, drop to $99 and add a 5th buyer, or phone the same pitch.\n4 x $125 = $500 by H72."


def run():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        probe_path = os.path.join(target_dir, ".writability-probe")
        with open(probe_path, "w", encoding="utf-8") as probe_handle:
            probe_handle.write("ok")
        os.remove(probe_path)
    except OSError:
        target_dir = os.getcwd()
        try:
            os.makedirs(target_dir, exist_ok=True)
        except OSError:
            pass
    target_file = os.path.join(target_dir, "entry.txt")
    with open(target_file, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    run()
