"""
Generate a synthetic news dataset with 10,000+ documents across 6 categories.
Each document is a realistic multi-sentence paragraph built from category-specific vocabulary.
"""

import random
import csv
import os

# Category-specific sentence templates and vocabulary
CATEGORIES = {
    "Technology": {
        "subjects": [
            "Apple", "Google", "Microsoft", "Amazon", "Tesla", "Meta", "OpenAI",
            "Samsung", "Intel", "NVIDIA", "SpaceX", "IBM", "Cisco", "Oracle",
            "Adobe", "Salesforce", "Netflix", "Uber", "Airbnb", "Twitter"
        ],
        "verbs": [
            "announced", "launched", "unveiled", "developed", "released",
            "introduced", "patented", "acquired", "invested in", "partnered with"
        ],
        "objects": [
            "a new artificial intelligence platform", "an advanced machine learning algorithm",
            "a revolutionary quantum computing chip", "a next-generation smartphone",
            "a cutting-edge cloud computing service", "an innovative cybersecurity solution",
            "a breakthrough in autonomous driving technology", "a new programming language",
            "a virtual reality headset", "an augmented reality framework",
            "a blockchain-based payment system", "a 5G network infrastructure",
            "a new data center in Europe", "a robotics automation platform",
            "a natural language processing engine", "a computer vision system",
            "an edge computing solution", "a new operating system update",
            "a semiconductor manufacturing facility", "a generative AI model"
        ],
        "details": [
            "The technology is expected to transform the industry significantly.",
            "Analysts predict this will generate billions in revenue.",
            "The innovation leverages deep learning and neural networks.",
            "Early adopters have reported impressive performance improvements.",
            "This development marks a major milestone in digital transformation.",
            "The product integrates seamlessly with existing enterprise systems.",
            "Industry experts are calling this a game-changing advancement.",
            "The company plans to expand the technology globally next quarter.",
            "Competitors are expected to respond with similar offerings.",
            "The technology has already received several patent approvals.",
            "Beta testing showed a significant reduction in processing time.",
            "The platform supports multiple programming languages and frameworks.",
            "Security features include end-to-end encryption and zero-trust architecture.",
            "The solution is designed for scalability and high availability.",
            "Cloud migration has been simplified with this new tool."
        ]
    },
    "Sports": {
        "subjects": [
            "LeBron James", "Lionel Messi", "Serena Williams", "Tom Brady",
            "Cristiano Ronaldo", "Lewis Hamilton", "Usain Bolt", "Naomi Osaka",
            "Patrick Mahomes", "Kevin Durant", "Novak Djokovic", "Tiger Woods",
            "Simone Biles", "Rafael Nadal", "Stephen Curry", "Mike Trout",
            "Connor McDavid", "Virat Kohli", "Max Verstappen", "Neymar"
        ],
        "verbs": [
            "scored", "won", "defeated", "dominated", "led the team to victory in",
            "broke records in", "signed a contract for", "announced retirement from",
            "made a comeback in", "celebrated a milestone in"
        ],
        "objects": [
            "the championship finals", "the World Cup tournament",
            "the Olympic Games", "the Grand Slam event",
            "the Super Bowl", "the NBA Finals",
            "the Premier League season", "the World Series",
            "the Formula One Grand Prix", "the Masters Tournament",
            "the UEFA Champions League", "a major league game",
            "the national championship", "an international friendly match",
            "the all-star game", "a record-breaking marathon",
            "the Davis Cup final", "the Cricket World Cup",
            "the Stanley Cup playoffs", "the PGA Championship"
        ],
        "details": [
            "The crowd erupted in celebration as the final whistle blew.",
            "Sports analysts are calling this one of the greatest performances ever.",
            "The team demonstrated exceptional teamwork and determination.",
            "Training camps have intensified ahead of the upcoming season.",
            "Fan engagement has reached an all-time high this season.",
            "The coaching staff credited rigorous preparation for the victory.",
            "Television ratings for the event shattered previous records.",
            "Sponsorship deals worth millions were announced following the win.",
            "The athlete credited their family and support staff for the achievement.",
            "Youth sports programs have seen increased enrollment after the event.",
            "The stadium was packed with enthusiastic supporters from both sides.",
            "Injury concerns had threatened participation but were overcome.",
            "The rivalry between the two teams has intensified dramatically.",
            "Post-game analysis highlighted several key strategic decisions.",
            "The performance earned widespread praise from former champions."
        ]
    },
    "Politics": {
        "subjects": [
            "The President", "Congress", "The Senate", "The Prime Minister",
            "The European Union", "The United Nations", "The Supreme Court",
            "The Federal Government", "The State Legislature", "The Parliament",
            "The Governor", "The Secretary of State", "The Defense Minister",
            "The Foreign Affairs Committee", "The Treasury Department",
            "The National Security Council", "The Electoral Commission",
            "The Constitutional Court", "Lawmakers", "Political analysts"
        ],
        "verbs": [
            "announced", "passed", "vetoed", "debated", "proposed",
            "signed into law", "rejected", "endorsed", "criticized",
            "approved"
        ],
        "objects": [
            "a comprehensive healthcare reform bill",
            "new immigration policy changes",
            "a major infrastructure spending package",
            "stricter environmental regulations",
            "a national defense budget increase",
            "tax reform legislation",
            "a diplomatic agreement with foreign nations",
            "election reform measures",
            "economic stimulus provisions",
            "a cybersecurity executive order",
            "climate change mitigation policies",
            "trade agreements with neighboring countries",
            "education funding reforms",
            "gun control legislation",
            "social security benefit adjustments",
            "foreign aid allocation changes",
            "minimum wage increase proposals",
            "housing affordability programs",
            "criminal justice reform bills",
            "pandemic preparedness legislation"
        ],
        "details": [
            "The decision has sparked intense debate across party lines.",
            "Public opinion polls show divided support for the measure.",
            "Opposition leaders have vowed to challenge the decision in court.",
            "The policy is expected to affect millions of citizens nationwide.",
            "International observers are closely monitoring the political developments.",
            "Bipartisan support was crucial in passing the legislation.",
            "Protests have erupted in several major cities across the country.",
            "Economic experts warn of potential long-term fiscal implications.",
            "The move is seen as a major shift in domestic policy direction.",
            "Campaign strategists are analyzing the impact on upcoming elections.",
            "Diplomatic relations with key allies may be affected by this decision.",
            "Constitutional scholars have weighed in on the legality of the measure.",
            "The legislation includes provisions for oversight and accountability.",
            "Lobbyists from various industries have expressed strong opinions.",
            "The policy aligns with campaign promises made during the election."
        ]
    },
    "Business": {
        "subjects": [
            "Wall Street", "The stock market", "Goldman Sachs", "JPMorgan Chase",
            "The Federal Reserve", "Warren Buffett", "Elon Musk", "Fortune 500 companies",
            "Silicon Valley startups", "The World Bank", "The IMF",
            "Venture capital firms", "The Dow Jones", "NASDAQ",
            "Small business owners", "The retail industry", "The housing market",
            "Cryptocurrency exchanges", "E-commerce platforms", "Global supply chains"
        ],
        "verbs": [
            "reported", "experienced", "announced", "projected", "invested",
            "expanded", "merged with", "acquired", "restructured", "diversified"
        ],
        "objects": [
            "record-breaking quarterly earnings",
            "a significant increase in market capitalization",
            "a major corporate restructuring plan",
            "expansion into emerging markets",
            "a strategic partnership with industry leaders",
            "a new venture capital fund",
            "innovative sustainable business practices",
            "a digital transformation initiative",
            "supply chain optimization strategies",
            "a comprehensive cost-reduction program",
            "new product lines targeting millennials",
            "an aggressive international expansion strategy",
            "a groundbreaking IPO on the stock exchange",
            "workforce development and training programs",
            "a shift toward subscription-based revenue models",
            "renewable energy investment portfolios",
            "mergers and acquisitions worth billions",
            "a consumer loyalty and rewards program",
            "real estate portfolio diversification",
            "artificial intelligence integration in operations"
        ],
        "details": [
            "Revenue growth exceeded analyst expectations by a wide margin.",
            "The move signals growing confidence in the global economic recovery.",
            "Investors responded positively with shares rising significantly.",
            "The strategy aims to capture market share in untapped regions.",
            "Economists predict this trend will continue through the fiscal year.",
            "Consumer spending data supports the optimistic business outlook.",
            "The company has set ambitious sustainability targets for the decade.",
            "Market analysts have upgraded their price target following the news.",
            "Competition in the sector has intensified with new market entrants.",
            "The CEO emphasized innovation as the key driver of future growth.",
            "Profit margins improved despite rising operational costs.",
            "The board of directors approved a significant dividend increase.",
            "Regulatory compliance remains a top priority for the organization.",
            "The quarterly report highlighted strong performance across all divisions.",
            "Employee satisfaction surveys indicate improved workplace culture."
        ]
    },
    "Health": {
        "subjects": [
            "The World Health Organization", "Medical researchers", "The CDC",
            "Pharmaceutical companies", "Public health officials", "The FDA",
            "Clinical trials", "Healthcare providers", "The NIH",
            "Epidemiologists", "Nutritionists", "Mental health experts",
            "Hospitals nationwide", "The medical community", "Biotech firms",
            "Vaccine developers", "Health insurance companies",
            "University research teams", "Pediatric specialists", "Oncologists"
        ],
        "verbs": [
            "announced", "discovered", "developed", "approved", "recommended",
            "published findings on", "warned about", "launched", "conducted",
            "confirmed"
        ],
        "objects": [
            "a breakthrough treatment for cancer",
            "a new vaccine against respiratory diseases",
            "promising results in gene therapy research",
            "advanced diagnostic tools using artificial intelligence",
            "guidelines for preventing chronic diseases",
            "a nationwide mental health awareness campaign",
            "a novel drug for treating autoimmune disorders",
            "a study linking diet to cardiovascular health",
            "telemedicine platforms for rural healthcare access",
            "a clinical trial for a rare genetic condition",
            "preventive screening recommendations for adults",
            "a wearable device for monitoring vital signs",
            "research on the gut microbiome and immune function",
            "a public health initiative to combat obesity",
            "a new antibiotic to fight drug-resistant bacteria",
            "protocols for managing pandemic response",
            "a mental health support program for veterans",
            "findings on the benefits of regular exercise",
            "a new surgical technique with faster recovery",
            "personalized medicine approaches using genomics"
        ],
        "details": [
            "The breakthrough could save millions of lives worldwide.",
            "Clinical trials showed a significant reduction in symptoms.",
            "Health experts emphasize the importance of early detection.",
            "The treatment has received fast-track approval from regulators.",
            "Patient outcomes improved dramatically in controlled studies.",
            "Researchers are optimistic about the long-term efficacy of the treatment.",
            "Public health campaigns are being planned to raise awareness.",
            "The discovery represents a paradigm shift in medical science.",
            "Funding for further research has been secured from multiple sources.",
            "Healthcare professionals are being trained on the new protocols.",
            "The study was published in a prestigious medical journal.",
            "Side effects were minimal in the majority of participants.",
            "Access to affordable healthcare remains a critical concern.",
            "The technology integrates with existing electronic health records.",
            "Prevention strategies are proving more cost-effective than treatment."
        ]
    },
    "Entertainment": {
        "subjects": [
            "Hollywood studios", "Netflix", "Disney", "Warner Bros",
            "Marvel Studios", "Spotify", "Taylor Swift", "The Grammy Awards",
            "Broadway", "The Oscars", "The Cannes Film Festival",
            "Independent filmmakers", "Music producers", "Streaming platforms",
            "Video game developers", "K-pop groups", "The music industry",
            "Animation studios", "Podcast creators", "Social media influencers"
        ],
        "verbs": [
            "released", "premiered", "announced", "produced", "launched",
            "streamed", "performed", "directed", "won awards for", "collaborated on"
        ],
        "objects": [
            "a blockbuster movie that shattered box office records",
            "a critically acclaimed television series",
            "a chart-topping album with record-breaking streams",
            "a groundbreaking documentary about climate change",
            "an immersive virtual reality concert experience",
            "a highly anticipated sequel to a beloved franchise",
            "an original screenplay that captivated audiences",
            "a live concert tour across multiple continents",
            "a new streaming platform with exclusive content",
            "an animated feature film for family audiences",
            "a viral music video with millions of views",
            "a podcast series exploring true crime stories",
            "a video game with revolutionary graphics",
            "a theatrical production that redefined modern drama",
            "a compilation album featuring top artists",
            "a reality TV show that became a cultural phenomenon",
            "a comedy special that received standing ovations",
            "a fashion collaboration with luxury designers",
            "a behind-the-scenes documentary about filmmaking",
            "a digital art exhibition in the metaverse"
        ],
        "details": [
            "Critics have praised the project for its originality and depth.",
            "Social media reactions have been overwhelmingly positive.",
            "The production features stunning visual effects and cinematography.",
            "Ticket sales have exceeded expectations in multiple markets.",
            "The artist credited their creative team for the success.",
            "Industry insiders predict major award nominations this season.",
            "Fan theories and discussions have gone viral across platforms.",
            "The soundtrack has topped charts in over thirty countries.",
            "Behind-the-scenes content has generated massive online engagement.",
            "The project showcases diverse talent from around the world.",
            "Streaming numbers have broken platform records within hours.",
            "The cultural impact of the release is being widely discussed.",
            "Merchandise sales have surged following the announcement.",
            "The collaboration marks a first in the entertainment industry.",
            "Audience engagement metrics indicate a highly loyal fan base."
        ]
    }
}


def generate_document(category: str) -> str:
    """Generate a single synthetic news document for a given category."""
    data = CATEGORIES[category]
    
    # Build 3-5 sentence paragraph
    num_sentences = random.randint(3, 5)
    sentences = []
    
    # First sentence: Subject + Verb + Object
    subject = random.choice(data["subjects"])
    verb = random.choice(data["verbs"])
    obj = random.choice(data["objects"])
    sentences.append(f"{subject} {verb} {obj}.")
    
    # Additional detail sentences
    used_details = random.sample(data["details"], min(num_sentences - 1, len(data["details"])))
    sentences.extend(used_details)
    
    return " ".join(sentences)


def generate_dataset(output_path: str, num_docs: int = 12000) -> None:
    """Generate a synthetic news dataset and save to CSV."""
    categories = list(CATEGORIES.keys())
    docs_per_category = num_docs // len(categories)
    
    documents = []
    for category in categories:
        for _ in range(docs_per_category):
            text = generate_document(category)
            documents.append({"text": text, "category": category})
    
    # Shuffle documents
    random.shuffle(documents)
    
    # Write to CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "category"])
        writer.writeheader()
        writer.writerows(documents)
    
    print(f"Generated {len(documents)} documents across {len(categories)} categories.")
    print(f"Dataset saved to: {output_path}")


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    output = os.path.join(project_dir, "data", "news_dataset.csv")
    generate_dataset(output)
