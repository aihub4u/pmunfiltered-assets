"""Sun 27 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-27"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "closure-hotel-checkout", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "Hotel checkout = project closure", "sub": "Checkout at 11. Papa in the shower at 10:55. Charger still in the socket."},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Done hai, chalo!\"", "blocks": [("example", "Family runs to the cab. Charger in the socket, Dadi's shawl in the cupboard."), ("body", "Work: the team jumps to the next project and nobody closes the old one.")]},
         {"tag": ("1. CHECK EVERY ROOM", GREEN), "title": "Get the sign-off", "blocks": [("example", "Mummy checks under the bed, in the bathroom, behind the curtain."), ("body", "Work: the client signs off on what was delivered. In writing.")]},
         {"tag": ("2. SETTLE THE BILL", AMBER), "title": "Close the money", "blocks": [("example", "Minibar, laundry, that extra mattress. Pay at the desk, not by email later."), ("body", "Work: close vendor invoices and stop time on the project code.")]},
         {"tag": ("3. HAND BACK THE KEYS", CORAL), "title": "Hand over properly", "blocks": [("example", "Keys go to reception. Not left on the bed with a note."), ("body", "Work: the support team gets docs, access and a contact name.")]},
         {"tag": ("4. ONE ALBUM", GREEN), "title": "Archive it in one place", "blocks": [("example", "All the trip photos in one family album, not on six phones."), ("body", "Work: final documents in one shared folder the next team can find.")]},
         {"tag": ("5. SAY THANK YOU", AMBER), "title": "Thank people by name", "blocks": [("example", "A tip for the housekeeping bhaiya. A thank-you to the driver."), ("body", "Work: thank the team by name and tell their managers what they did.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Leave nothing in the room", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Checkout at 11. Papa in the shower at 10:55. Charger still in the socket 🏨🔌😂\n\n"
                "Hotel checkout is literally project closure:\n"
                "🛏️ Check every room = get the client sign-off\n"
                "🧾 Settle the bill = close invoices and the project code\n"
                "🔑 Keys to reception = hand over to the support team\n"
                "📸 One family album = archive docs in one place\n"
                "🙏 Tip the housekeeping bhaiya = thank the team by name\n\n"
                "Year-end tip for project managers: close the old project before the new year starts.\n\n"
                "Send this to the colleague who left a project \"open\" since March 👇\n\n"
                "#projectmanagement #projectmanager #projectclosure #pmlife #yearend"},
]
