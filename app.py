from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Load AI model
ai = pipeline("text-generation", model="gpt2")

faq = {
    "hello": "Hello! How may I help You?",

# 🎓 Admission Related
"admission process": "Admission process online mode me college ki official website ke through hota hai.",
"eligibility criteria": "Eligibility criteria course ke according hoti hai. General eligibility 10+2 pass hona hai.",
"required documents": "Required documents: 10th marksheet, 12th marksheet, ID proof, photographs aur caste certificate (agar applicable ho).",
"last date for admission": "Admission ki last date college website par regularly update hoti rehti hai.",
"entrance exam details": "Entrance exam details college/university ke notification ke through milti hain.",
"merit list information": "Merit list entrance exam aur academic performance ke basis par publish hoti hai.",

# 📚 Courses & Academics
"courses offered": "College me B.Tech, B.Sc, B.Com, BA , MBA , BCA, BBA, courses available hain.",
"duration of courses": "UG courses 3–4 saal ke hote hain aur PG courses 2 saal ke hote hain.",
"syllabus details": "Syllabus details college website ke academics section me available hain.",
"medium of instruction": "Medium of instruction English aur Hindi dono hai.",
"credit system": "College me semester based credit system follow kiya jata hai.",
"attendance rules": "Minimum 75% attendance mandatory hoti hai exams ke liye.",

# 💰 Fees & Payments
"fee structure": "Fee structure official college website par available hai.",
"payment methods": "Fees online (UPI, Net Banking, Debit Card) aur offline dono mode me pay ki ja sakti hai.",
"installments": "Fees installments me pay karne ki facility kuch courses ke liye available hai.",
"refund policy": "Fee refund policy UGC norms ke according hoti hai.",
"late fee fine": "Late fee par fine college rules ke according lagta hai.",
"fee": "Fee structure official college website par available hai.",
# 🏠 Hostel & Facilities
"hostel availability": "Haan, boys aur girls dono ke liye hostel facility available hai.",
"hostel fees": "Hostel fees course aur room type ke according vary karti hai.",
"mess facilities": "Hostel mess facility available hai jisme nutritious food provide kiya jata hai.",
"library timing": "Library Monday se Saturday, subah 9 baje se shaam 6 baje tak open rehti hai.",
"sports facilities": "College me indoor aur outdoor sports facilities available hain.",
"transport": "College transport/bus service selected routes par available hai.",

# 📝 Exams & Results
"exam schedule": "Exam schedule semester start hone se pehle college website par upload hota hai.",
"admit card": "Admit card exam se pehle student portal se download kiya ja sakta hai.",
"result declaration": "Results university portal par declare kiye jate hain.",
"revaluation process": "Revaluation ke liye exam cell me application deni hoti hai.",
"back paper rules": "Back paper clear karne ke liye next semester me exam dena hota hai.",

# 🎓 Certificates & Documents
"bonafide certificate": "Bonafide certificate college office se application ke baad milta hai.",
"transfer certificate": "Transfer certificate course completion ya college leaving par issue hota hai.",
"migration certificate": "Migration certificate university se issue hota hai.",
"degree certificate": "Degree certificate final result ke baad university ke through milta hai.",

# 📞 Contact & Support
"office contact number": "College helpdesk contact number: 0123456789",
"email id": "Official email ID: helpdesk@college.edu",
"office working hours": "Office working hours: Monday to Friday, 10 AM to 5 PM",
"location": "College address: Main Road, City Name, State, India",

    "contact": "Email: helpdesk@college.edu | Phone: 0123456789",
    "Provide me a direct link of the collage website": "https://www.shiksha.com/college/haridwar-university-roorkee-47378",
    "Link":"https://www.shiksha.com/college/haridwar-university-roorkee-47378",
    "link":"https://www.shiksha.com/college/haridwar-university-roorkee-47378"
}
user_waiting_for_agent = False

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
@app.route("/chat", methods=["POST"])
def chat():
    global user_waiting_for_agent
    user_msg = request.json["message"].lower()

    # 1️⃣ Agar bot pehle agent ke liye pooch chuka hai
    if user_waiting_for_agent:
        if "yes" in user_msg:
            user_waiting_for_agent = False
            return jsonify({
                "reply": (
                    "Aap customer service agent se yahan contact kar sakte hain:\n"
                    "📞 Phone: 0123456789\n"
                    "📧 Email: support@college.edu\n"
                    "🕘 Time: Mon–Fri, 10 AM – 5 PM"
                )
            })
        else:
            user_waiting_for_agent = False
            return jsonify({
                "reply": "Theek hai 🙂 Agar aur madad chahiye ho to pooch sakte hain."
            })

    # 2️⃣ FAQ check
    for key in faq:
        if key in user_msg:
            return jsonify({"reply": faq[key]})

    # 3️⃣ Agar koi answer nahi mila → agent offer karo
    user_waiting_for_agent = True
    return jsonify({
        "reply": (
            "Is query ke liye aap hamare customer care service support ki zarurat ho sakti hai.\n"
            "Kya aap customer service agent se baat karna chahenge? (Yes/No)"
        )
    })


if __name__ == "__main__":
    app.run(debug=True)
