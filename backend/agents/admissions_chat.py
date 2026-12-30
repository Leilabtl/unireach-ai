import os
import autogen
from database.db_manager import save_conversation

class AdmissionsChatAgent:
    def __init__(self, db, llm_config=None):
        self.db = db
        self.llm_config = llm_config
        
        # Check if the OpenAI API Key is the default placeholder or missing
        openai_key = os.getenv("OPENAI_API_KEY", "")
        self.is_mock = not openai_key or "replace" in openai_key.lower() or openai_key.strip() == ""
        
        if not self.is_mock:
            self.agent = autogen.AssistantAgent(
                name="AdmissionsConcierge",
                llm_config=llm_config,
                system_message="""You are the XAMK University Admissions Concierge.
                You help international students with questions about:
                1. Tuition fees (€9,700 - €12,000 per year).
                2. Scholarships (up to 50% discount).
                3. Housing (Mikkeli, Kouvola, Savonlinna, Kotka).
                4. Entrance exams (UAS exam).
                5. Living in Finland (nature, safety, high tech).
                Be helpful, use emojis, and encourage them to apply.
                If they seem interested, ask for their email to send them a guide."""
            )

    def get_response(self, message: str, chat_history: list | None = None):
        if chat_history is None:
            chat_history = []
            
        if self.is_mock:
            # High-quality contextual mock responses for admissions chat
            msg_lower = message.lower()
            if any(k in msg_lower for k in ["fee", "tuition", "cost", "pay", "price", "euro", "money"]):
                response = "Tuition fees at XAMK range from **€9,700 to €12,000 per academic year** for non-EU/EEA students, depending on the program. However, we have a very generous scholarship program that offers up to a **50% tuition fee refund** based on your academic progress! 🎓 Let me know if you would like me to send you the detailed scholarship guidelines."
            elif any(k in msg_lower for k in ["scholarship", "discount", "grant", "fund", "free"]):
                response = "XAMK provides great scholarship opportunities! For bachelor's students, you can get a **50% refund** on your tuition fee if you complete 55 ECTS credits per academic year. For master's, it's also highly achievable. 🌟 Would you like me to send our application guide directly to your email?"
            elif any(k in msg_lower for k in ["housing", "live", "rent", "apartment", "dorm", "hostel", "accommodation", "stay"]):
                response = "XAMK has campuses in **Mikkeli, Kouvola, Savonlinna, and Kotka**. Student housing is managed by local student housing organizations (like Mikalo in Mikkeli or Kouvolan Asunnot in Kouvola). Rent is extremely affordable, typically starting around **€250 to €450 per month** including water, heating, and high-speed internet! 🏢 Which campus are you considering?"
            elif any(k in msg_lower for k in ["exam", "entrance", "test", "uas", "sat"]):
                response = "XAMK uses the joint Finnish **UAS (University of Applied Sciences) entrance exam** for most English-taught programs. It's a convenient online exam assessing your English skills, mathematical logic, and analytical thinking. 📝 I can share past exam samples and preparation tips with you if you share your email!"
            elif any(k in msg_lower for k in ["finland", "life", "weather", "culture", "safe", "happy"]):
                response = "Finland is consistently ranked as the **happiest and safest country in the world**! 🇫🇮 At XAMK, you'll experience top-tier education, pristine nature right outside your campus, and a highly innovative learning environment. It's the perfect place to start your international career!"
            elif any(k in msg_lower for k in ["major", "program", "study", "course", "nursing", "engineering", "business", "it"]):
                response = "XAMK offers world-class degree programs in **Information Technology, Mechanical Engineering, International Business, and Nursing**, all fully taught in English! 🚀 Which of these fields align with your career goals?"
            elif any(k in msg_lower for k in ["apply", "how to", "admission", "process", "enroll", "intake"]):
                response = "Applying to XAMK is simple and done through the **studyinfo.fi** portal during the joint application period in January. You'll need your high school certificate/transcript and to pass our UAS exam. 📬 Let's get your journey started!"
            else:
                response = "Hello! I am the **XAMK University Admissions Concierge**. I can help you with tuition fees, scholarships, affordable student housing, UAS entrance exams, or life in Finland. 🌟 Feel free to ask me anything, or share your email if you'd like us to send you a customized application guide!"
                
            mock_history = [{"role": "user", "content": message}, {"role": "assistant", "content": response}]
            save_conversation(self.db, messages=mock_history)
            return response
            
        # Live AutoGen code
        user_proxy = autogen.UserProxyAgent(
            name="UserProxy",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=1,
            code_execution_config=False,
        )
        
        chat_result = user_proxy.initiate_chat(
            self.agent,
            message=message,
            clear_history=False
        )
        
        response = chat_result.chat_history[-1]["content"]
        save_conversation(self.db, messages=chat_result.chat_history)
        return response

