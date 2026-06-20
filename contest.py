# ============================================================
#      📸 PHOTOGRAPHY CONTEST MANAGEMENT SYSTEM 📸
#      A Professional CLI Tool for Managing Contests
# ============================================================

# --- Storage ---
photos     = []
# --- Language Settings ---
language = "english"

messages = {
    "english": {
        "banner_title"  : "📸  PHOTOGRAPHY CONTEST MANAGEMENT SYSTEM  📸",
        "banner_sub"    : "Capture. Submit. Win!",
        "submit"        : "📸  Submit Photo",
        "view"          : "🖼️   View All Submissions",
        "judge"         : "⭐  Judge a Photo",
        "results"       : "🏆  View Results & Winner",
        "rules"         : "📋  View Contest Rules",
        "delete"        : "🗑️   Delete Submission",
        "exit"          : "🚪  Exit",
        "winner"        : "🏆  WINNER",
        "success"       : "✅",
        "error"         : "❌",
        "empty"         : "This field cannot be empty!",
        "no_photos"     : "No photos submitted yet!",
        "goodbye"       : "👋  Thank you for using Photography Contest System!\n  📸  Keep Clicking, Keep Winning!",
    },
    "telugu": {
        "banner_title"  : "📸  ఫోటోగ్రఫీ పోటీ మేనేజ్‌మెంట్ సిస్టమ్  📸",
        "banner_sub"    : "క్లిక్ చేయి. సబ్మిట్ చేయి. గెలువు!",
        "submit"        : "📸  ఫోటో సబ్మిట్ చేయి",
        "view"          : "🖼️   అన్ని సబ్మిషన్లు చూడు",
        "judge"         : "⭐  ఫోటో జడ్జ్ చేయి",
        "results"       : "🏆  రిజల్ట్స్ మరియు విజేత",
        "rules"         : "📋  పోటీ నియమాలు చూడు",
        "delete"        : "🗑️   సబ్మిషన్ తొలగించు",
        "exit"          : "🚪  నిష్క్రమించు",
        "winner"        : "🏆  విజేత",
        "success"       : "✅",
        "error"         : "❌",
        "empty"         : "ఈ field ఖాళీగా వదలకు!",
        "no_photos"     : "ఇంకా ఫోటోలు సబ్మిట్ కాలేదు!",
        "goodbye"       : "👋  ఫోటోగ్రఫీ పోటీ సిస్టమ్ వాడినందుకు ధన్యవాదాలు!\n  📸  క్లిక్ చేస్తూ ఉండు, గెలుస్తూ ఉండు!",
    },
    "hindi": {
        "banner_title"  : "📸  फोटोग्राफी प्रतियोगिता प्रबंधन प्रणाली  📸",
        "banner_sub"    : "क्लिक करो. जमा करो. जीतो!",
        "submit"        : "📸  फोटो जमा करें",
        "view"          : "🖼️   सभी प्रविष्टियाँ देखें",
        "judge"         : "⭐  फोटो जज करें",
        "results"       : "🏆  परिणाम और विजेता",
        "rules"         : "📋  प्रतियोगिता नियम देखें",
        "delete"        : "🗑️   प्रविष्टि हटाएं",
        "exit"          : "🚪  बाहर निकलें",
        "winner"        : "🏆  विजेता",
        "success"       : "✅",
        "error"         : "❌",
        "empty"         : "यह field खाली नहीं छोड़ें!",
        "no_photos"     : "अभी तक कोई फोटो जमा नहीं हुई!",
        "goodbye"       : "👋  फोटोग्राफी प्रतियोगिता सिस्टम का उपयोग करने के लिए धन्यवाद!\n  📸  क्लिक करते रहो, जीतते रहो!",
    }
}

def msg(key):
    return messages[language][key]
judges     = []
results    = []

# ============================================================
#  DISPLAY HELPERS
# ============================================================

def print_banner():
    print("\n")
    print("=" * 60)
    print("  📸  PHOTOGRAPHY CONTEST MANAGEMENT SYSTEM  📸")
    print("  Capture. Submit. Win!")
    print("=" * 60)
    print()

def print_separator():
    print("-" * 60)

def print_success(message):
    print(f"\n  ✅  {message}")

def print_error(message):
    print(f"\n  ❌  {message}")

def print_info(message):
    print(f"\n  ℹ️   {message}")

def get_input(prompt):
    while True:
        value = input(f"  👉  {prompt}: ").strip()
        if value:
            return value
        else:
            print_error("This field cannot be empty!")

def print_stars(rating):
    try:
        rating = int(rating)
        return "⭐" * rating + "☆" * (5 - rating)
    except:
        return "☆☆☆☆☆"

# ============================================================
#  DISPLAY CONTEST RULES
# ============================================================

def view_contest_rules():
    print("\n")
    print("=" * 60)
    print("  📋  CONTEST RULES")
    print("=" * 60)
    print("""
  1. 📸  One photo submission per participant.
  2. 🖼️   Photos must be original work only.
  3. 📝  Title and description are mandatory.
  4. ⭐  Judging is based on creativity & quality.
  5. 🏆  Highest rated photo wins the contest.
  6. 📅  All submissions must be on time.
  7. 🚫  No plagiarism allowed.
    """)
    print_separator()

# ============================================================
#  FEATURE 1: SUBMIT PHOTO
# ============================================================

def submit_photo():
    print("\n")
    print("=" * 60)
    print("  📸  SUBMIT YOUR PHOTO")
    print("=" * 60)

    # Check if participant already submitted
    participant_name = get_input("Your Full Name")
    for p in photos:
        if p["participant"].lower() == participant_name.lower():
            print_error(f"'{participant_name}' already submitted a photo!")
            return

    title       = get_input("Photo Title")
    description = get_input("Photo Description")
    category    = get_input("Category (Nature/Portrait/Street/Abstract/Other)")
    file_path   = get_input("Photo File Path (e.g. /photos/sunset.jpg)")

    photo = {
        "id"          : len(photos) + 1,
        "participant" : participant_name,
        "title"       : title,
        "description" : description,
        "category"    : category,
        "file_path"   : file_path,
        "scores"      : [],
        "avg_score"   : 0
    }

    photos.append(photo)
    print_success(f"Photo '{title}' submitted successfully! 🎉")

# ============================================================
#  FEATURE 2: VIEW ALL SUBMISSIONS
# ============================================================

def view_submissions():
    print("\n")
    print("=" * 60)
    print("  🖼️   ALL PHOTO SUBMISSIONS")
    print("=" * 60)

    if not photos:
        print_info("No photos submitted yet!")
        return

    print(f"\n  Total Submissions: {len(photos)}\n")

    for p in photos:
        print_separator()
        print(f"  📸  Photo #{p['id']}")
        print(f"  👤  Participant  : {p['participant']}")
        print(f"  🏷️   Title        : {p['title']}")
        print(f"  📝  Description  : {p['description']}")
        print(f"  🎯  Category     : {p['category']}")
        print(f"  🖼️   File Path    : {p['file_path']}")
        if p["scores"]:
            print(f"  ⭐  Avg Score   : {print_stars(round(p['avg_score']))} ({p['avg_score']:.1f}/5)")
        else:
            print(f"  ⭐  Avg Score   : Not judged yet")
    print_separator()

# ============================================================
#  FEATURE 3: JUDGE / RATE PHOTO
# ============================================================

def judge_photo():
    print("\n")
    print("=" * 60)
    print("  ⭐  JUDGE A PHOTO")
    print("=" * 60)

    if not photos:
        print_info("No photos to judge yet!")
        return

    # Show all photos
    print("\n  Available Photos:\n")
    for p in photos:
        print(f"  [{p['id']}] {p['title']} — by {p['participant']}")

    choice = input("\n  👉  Enter Photo ID to Judge: ").strip()

    try:
        pid = int(choice)
        photo = next((p for p in photos if p["id"] == pid), None)

        if not photo:
            print_error("Invalid Photo ID!")
            return

        judge_name = get_input("Your Name (Judge)")

        # Check if already judged
        if judge_name.lower() in [j.lower() for j in photo.get("judges_list", [])]:
            print_error(f"'{judge_name}' already judged this photo!")
            return

        # Get scores
        print("\n  Rate on these criteria (1-5 each):\n")

        def get_score(criteria):
            while True:
                score = input(f"  👉  {criteria} (1-5): ").strip()
                if score in ["1","2","3","4","5"]:
                    return int(score)
                print_error("Enter 1 to 5 only!")

        creativity  = get_score("Creativity")
        composition = get_score("Composition")
        quality     = get_score("Quality")
        originality = get_score("Originality")

        avg = (creativity + composition + quality + originality) / 4

        photo["scores"].append(avg)
        if "judges_list" not in photo:
            photo["judges_list"] = []
        photo["judges_list"].append(judge_name)

        # Update average
        photo["avg_score"] = sum(photo["scores"]) / len(photo["scores"])

        print_success(f"Photo judged successfully! Score: {avg:.1f}/5 🎉")

    except ValueError:
        print_error("Invalid input!")

# ============================================================
#  FEATURE 4: VIEW RESULTS / WINNER
# ============================================================

def view_results():
    print("\n")
    print("=" * 60)
    print("  🏆  CONTEST RESULTS")
    print("=" * 60)

    judged = [p for p in photos if p["scores"]]

    if not judged:
        print_info("No photos judged yet!")
        return

    # Sort by avg score
    ranked = sorted(judged, key=lambda x: x["avg_score"], reverse=True)

    print(f"\n  {'Rank':<6} {'Title':<20} {'Participant':<20} {'Score'}")
    print("  " + "-" * 55)

    medals = ["🥇", "🥈", "🥉"]

    for i, p in enumerate(ranked):
        medal = medals[i] if i < 3 else f"#{i+1}"
        print(f"  {medal:<6} {p['title']:<20} {p['participant']:<20} {p['avg_score']:.1f}/5")

    print("\n")
    print("=" * 60)
    print(f"  🏆  WINNER: {ranked[0]['title']} by {ranked[0]['participant']}")
    print(f"  ⭐  Score : {print_stars(round(ranked[0]['avg_score']))} ({ranked[0]['avg_score']:.1f}/5)")
    print("=" * 60)

# ============================================================
#  FEATURE 5: DELETE SUBMISSION
# ============================================================

def delete_submission():
    print("\n")
    print("=" * 60)
    print("  🗑️   DELETE SUBMISSION")
    print("=" * 60)

    if not photos:
        print_info("No photos to delete!")
        return

    for p in photos:
        print(f"  [{p['id']}] {p['title']} — by {p['participant']}")

    choice = input("\n  👉  Enter Photo ID to Delete: ").strip()

    try:
        pid = int(choice)
        photo = next((p for p in photos if p["id"] == pid), None)

        if not photo:
            print_error("Invalid Photo ID!")
            return

        confirm = input(f"\n  ⚠️   Delete '{photo['title']}'? (yes/no): ").strip().lower()
        if confirm == "yes":
            photos.remove(photo)
            print_success(f"'{photo['title']}' deleted successfully!")
        else:
            print_info("Deletion cancelled!")

    except ValueError:
        print_error("Invalid input!")

# ============================================================
#  MAIN MENU
# ============================================================

def main_menu():
    global language
    while True:
        print("\n  🌐  Select Language / భాష ఎంచుకో / भाषा चुनें:")
        print("  [1]  English")
        print("  [2]  Telugu — తెలుగు")
        print("  [3]  Hindi — हिंदी")
        lang_choice = input("\n  👉  Enter (1-3): ").strip()
        if lang_choice == "1":
            language = "english"
        elif lang_choice == "2":
            language = "telugu"
        elif lang_choice == "3":
            language = "hindi"
        print_banner()
        print("  📋  MAIN MENU\n")
        print(f"  [1]  {msg('submit')}")
        print(f"  [2]  {msg('view')}")
        print(f"  [3]  {msg('judge')}")
        print(f"  [4]  {msg('results')}")
        print(f"  [5]  {msg('rules')}")
        print(f"  [6]  {msg('delete')}")
        print(f"  [7]  {msg('exit')}")
        print()
        print_separator()
        choice = input("  👉  Enter your choice (1-7): ").strip()
        if   choice == "1": submit_photo()
        elif choice == "2": view_submissions()
        elif choice == "3": judge_photo()
        elif choice == "4": view_results()
        elif choice == "5": view_contest_rules()
        elif choice == "6": delete_submission()
        elif choice == "7":
            print("\n" + "=" * 60)
            print(f"  {msg('goodbye')}")
            print("=" * 60 + "\n")
            break
        else:
            print_error("Invalid choice! Enter 1-7!")
        input("\n  🔁  Press ENTER to go back to Main Menu...")

# ============================================================
#  PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main_menu()