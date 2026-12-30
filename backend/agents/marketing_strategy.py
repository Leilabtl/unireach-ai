import os
import autogen
from typing import Dict, Any
from database.db_manager import save_marketing_plan

HOFSTEDE_DATA = {
    "VN": {"individualism": 20, "power_distance": 70, "uncertainty_avoidance": 30},
    "IN": {"individualism": 48, "power_distance": 77, "uncertainty_avoidance": 40},
    "NG": {"individualism": 30, "power_distance": 80, "uncertainty_avoidance": 55},
    "BR": {"individualism": 38, "power_distance": 69, "uncertainty_avoidance": 76},
    "DE": {"individualism": 67, "power_distance": 35, "uncertainty_avoidance": 65},
    "PK": {"individualism": 14, "power_distance": 55, "uncertainty_avoidance": 70},
    "CN": {"individualism": 20, "power_distance": 80, "uncertainty_avoidance": 30},
    "ID": {"individualism": 14, "power_distance": 78, "uncertainty_avoidance": 48},
    "BD": {"individualism": 20, "power_distance": 80, "uncertainty_avoidance": 60},
}

DATAREPORTAL_MAPPING = {
    "VN": "TikTok, Facebook",
    "IN": "WhatsApp, YouTube, Instagram",
    "NG": "WhatsApp, Facebook",
    "BR": "Instagram, WhatsApp",
    "DE": "LinkedIn, Instagram",
    "PK": "WhatsApp, YouTube, Facebook",
    "CN": "WeChat, Douyin, RED",
    "ID": "Instagram, WhatsApp, TikTok",
    "BD": "Facebook, WhatsApp, YouTube",
}

class MarketingStrategyAgent:
    def __init__(self, db, llm_config=None):
        self.db = db
        self.llm_config = llm_config
        
        # Check if the OpenAI API Key is the default placeholder or missing
        openai_key = os.getenv("OPENAI_API_KEY", "")
        self.is_mock = not openai_key or "replace" in openai_key.lower() or openai_key.strip() == ""
        
        if not self.is_mock:
            self.agent = autogen.AssistantAgent(
                name="StrategyGenerator",
                llm_config=llm_config,
                system_message="""You are a high-level marketing strategist and creative director for XAMK University.
                Your job is to generate specific marketing assets based on the country tier.
                Tier 1 (Digital): Social media ad copy and platform strategy.
                Tier 2 (Mixed): Hybrid plan with WhatsApp message templates.
                Tier 3 (Low-Infra): Radio scripts and embassy partnership letters.
                Use cultural context from Hofstede dimensions if provided."""
            )

    def generate_plan(self, country_obj):
        iso = country_obj.iso_code
        tier = country_obj.tier
        cultural = HOFSTEDE_DATA.get(iso, {"individualism": 50, "power_distance": 50})
        
        plan = {
            "tier": tier,
            "language": "English" if iso in ["IN", "NG", "PK"] else "Local",
            "cultural_tone": "Formal" if cultural['power_distance'] > 60 else "Casual",
            "recommended_channels": [],
            "content_style": "",
            "priority_score": round(country_obj.outbound_mobility * 0.6 + country_obj.english_proficiency * 0.4, 1)
        }

        if tier == 1:
            plan["recommended_channels"] = DATAREPORTAL_MAPPING.get(iso, "Social Media").split(", ")
            plan["content_style"] = "Short-form video, influencer testimonials"
        elif tier == 2:
            plan["recommended_channels"] = DATAREPORTAL_MAPPING.get(iso, "WhatsApp, Facebook").split(", ") + ["SMS Fallback"]
            plan["content_style"] = "Direct messaging, localized infographics"
        else:
            plan["recommended_channels"] = ["Local Radio", "Embassy Outreach", "SMS"]
            plan["content_style"] = "Audio scripts, formal printed letters"

        if self.is_mock:
            # High quality mock response strategy
            if tier == 1:
                plan["assets"] = f"""### Social Media Ad Headlines for XAMK in {country_obj.name}
1. 🚀 **Study in Finland - The Safest & Happiest Country in the World!**
   *Get a world-class degree in English at XAMK and jumpstart your global career. Up to 50% scholarships available!*
2. 🎓 **XAMK degree + Pristine Finnish Nature = The Ultimate Student Experience!**
   *Explore our high-tech campuses in Mikkeli, Kouvola, Savonlinna, and Kotka.*
3. 💼 **Turn Your Passion Into a Global Career with XAMK IT & Engineering!**
   *No-cost online entrance exams. Apply now!*

### Direct WhatsApp Outreach Template
"Hi [Student Name]! 🌟 Are you ready to take your education to the next level? XAMK University in Finland offers premier English-taught degrees in IT, Engineering, Business, and Nursing. 
✅ Affordable tuition & 50% scholarships
✅ Low cost of living starting at €250/month
✅ Post-graduation work permit in Finland

Reply 'INFO' to chat with our admissions concierge directly! 🇫🇮"
"""
            elif tier == 2:
                plan["assets"] = f"""### Social Media Ad Headlines for XAMK in {country_obj.name}
1. 🎓 **Upgrade Your Future at XAMK University, Finland!**
   *Join thousands of international students in Europe. Practical learning, modern campuses, and high employment rates.*
2. 🌟 **Your Pathway to Europe: 50% Tuition Scholarships at XAMK!**
   *Apply online easily with our local entrance exam guidelines.*

### Direct WhatsApp Outreach Template
"Hello! 🚀 Finland is calling! XAMK University is currently accepting applications for our world-class Bachelor's & Master's programs in English. 
🎓 **Why XAMK?**
- Generous scholarships refunding 50% of tuition fees.
- Safe, friendly, and clean environment.
- Localized student housing from €250/month.
👉 Tap this link to get your free application guide: [Link]"
"""
            else:
                plan["assets"] = f"""### 30-Second Radio Script for XAMK Recruitment
*[Sound of upbeat, modern electronic music fading in]*
**Narrator (Inspiring & Warm):** "Are you dreaming of an international career in technology, business, or healthcare? Look no further than XAMK University in Finland! Experience top-ranked European education with high employment rates and generous scholarship programs. Apply today directly from your smartphone at studyinfo.fi. Your future starts in Finland, the happiest country in the world!"
*[Sound of wind chimes and music fading out]*

### Paragraph for Embassy/Education Partnership Letter
"Subject: Request for Partnership in Promoting Higher Education Opportunities in Finland

Dear Director of International Cooperation,
On behalf of South-Eastern Finland University of Applied Sciences (XAMK), we would like to express our interest in partnering with your office to promote high-quality European education opportunities to students in {country_obj.name}. XAMK offers cutting-edge, English-taught programs in critical fields such as Information Technology, Environmental Engineering, and Nursing. We provide comprehensive scholarship options and extensive student support to ensure academic and professional success for your country's brightest minds. We look forward to exploring possibilities for joint information seminars and institutional collaboration."
"""
            # Save to DB
            save_marketing_plan(self.db, country_obj.id, plan)
            return plan

        # Use LLM to generate assets
        prompt = f"""Generate marketing assets for XAMK University recruitment in {country_obj.name}.
        Tier: {tier}
        Cultural Context: Individualism {cultural['individualism']}, Power Distance {cultural['power_distance']}.
        Primary Majors: Engineering, Business, Nursing.
        
        If Tier 1/2: Provide 3 social media ad headlines and 1 WhatsApp template.
        If Tier 3: Provide a 30-second radio script and a 1-paragraph embassy letter.
        """
        
        # Simple initiate_chat to get asset
        user_proxy = autogen.UserProxyAgent(name="Proxy", human_input_mode="NEVER", max_consecutive_auto_reply=0)
        chat_res = user_proxy.initiate_chat(self.agent, message=prompt, clear_history=True)
        
        plan["assets"] = chat_res.chat_history[-1]["content"]
        
        # Save to DB
        save_marketing_plan(self.db, country_obj.id, plan)
        
        return plan

