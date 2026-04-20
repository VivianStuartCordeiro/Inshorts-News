from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from news.models import Category, Article
from django.utils import timezone
from datetime import timedelta
import random


CATEGORIES = [
    {'name': 'All', 'slug': 'all', 'icon': '🌐', 'color': '#FF6B35', 'order': 0},
    {'name': 'India', 'slug': 'india', 'icon': '🇮🇳', 'color': '#FF9933', 'order': 1},
    {'name': 'World', 'slug': 'world', 'icon': '🌍', 'color': '#4A90E2', 'order': 2},
    {'name': 'Business', 'slug': 'business', 'icon': '💼', 'color': '#27AE60', 'order': 3},
    {'name': 'Technology', 'slug': 'technology', 'icon': '💻', 'color': '#9B59B6', 'order': 4},
    {'name': 'Sports', 'slug': 'sports', 'icon': '🏏', 'color': '#E74C3C', 'order': 5},
    {'name': 'Entertainment', 'slug': 'entertainment', 'icon': '🎬', 'color': '#F39C12', 'order': 6},
    {'name': 'Science', 'slug': 'science', 'icon': '🔬', 'color': '#1ABC9C', 'order': 7},
    {'name': 'Politics', 'slug': 'politics', 'icon': '🏛️', 'color': '#E67E22', 'order': 8},
    {'name': 'Health', 'slug': 'health', 'icon': '❤️', 'color': '#EC407A', 'order': 9},
    {'name': 'Automobile', 'slug': 'automobile', 'icon': '🚗', 'color': '#546E7A', 'order': 10},
    {'name': 'Fashion', 'slug': 'fashion', 'icon': '👗', 'color': '#AB47BC', 'order': 11},
]

SAMPLE_ARTICLES = [
    {
        'title': 'India\'s GDP Growth Hits 8.4% in Q3, Surpasses China as Fastest Growing Major Economy',
        'short_description': 'India\'s economy expanded by 8.4% in the third quarter, surpassing all major economies including China\'s 5.2% growth. The finance ministry attributed this to robust manufacturing output, strong consumer spending, and record-high GST collections of ₹1.87 lakh crore in December.',
        'source_name': 'Economic Times',
        'category_slug': 'business',
        'image_url': 'https://picsum.photos/seed/india-gdp/800/400',
        'is_featured': True,
    },
    {
        'title': 'OpenAI Launches GPT-5 with Unprecedented Reasoning Capabilities, Passes Bar Exam with 98% Score',
        'short_description': 'OpenAI unveiled GPT-5, achieving human-expert level performance across medicine, law, and engineering benchmarks. The model scored 98% on the bar exam, 96% on USMLE medical licensing, and can now handle hour-long complex reasoning tasks without errors.',
        'source_name': 'TechCrunch',
        'category_slug': 'technology',
        'image_url': 'https://picsum.photos/seed/openai-gpt5/800/400',
        'is_featured': False,
    },
    {
        'title': 'Virat Kohli Scores 50th Test Century, Breaks Sachin Tendulkar\'s World Record',
        'short_description': 'Virat Kohli reached a historic milestone by scoring his 50th Test century against Australia at the MCG, surpassing Sachin Tendulkar\'s record of 51 centuries in 14 more innings. The innings secured India\'s series win and Kohli\'s place as the greatest batter of his era.',
        'source_name': 'Cricinfo',
        'category_slug': 'sports',
        'image_url': 'https://picsum.photos/seed/kohli-century/800/400',
    },
    {
        'title': 'ISRO Successfully Launches Chandrayaan-4, First Indian Astronaut to Orbit Moon',
        'short_description': 'ISRO\'s Chandrayaan-4 mission successfully placed Indian astronaut Group Captain Shubhanshu Shukla into lunar orbit, marking India\'s first crewed Moon mission. The spacecraft will conduct 14 days of lunar surveys before returning. Prime Minister Modi called it a "new dawn for Bharatiya space ambitions."',
        'source_name': 'NDTV',
        'category_slug': 'science',
        'image_url': 'https://picsum.photos/seed/isro-moon/800/400',
        'is_featured': True,
    },
    {
        'title': 'Mumbai Indians Win IPL 2024 Final, Rohit Sharma Lifts Record 6th Trophy',
        'short_description': 'Mumbai Indians defeated Chennai Super Kings by 8 wickets in a dominant IPL 2024 final at Narendra Modi Stadium. Rohit Sharma\'s 76*(48) and Jasprit Bumrah\'s figures of 4/22 powered the five-time champions to a record sixth title, surpassing Chennai\'s five trophies.',
        'source_name': 'BCCI',
        'category_slug': 'sports',
        'image_url': 'https://picsum.photos/seed/ipl-final/800/400',
    },
    {
        'title': 'Apple Announces iPhone 16 with Revolutionary AI Chip, Kills Touch ID Forever',
        'short_description': 'Apple revealed the iPhone 16 lineup featuring the new A18 Bionic chip with on-device AI processing, completing its transition away from Touch ID. The device can generate images, summarize emails, and answer questions about on-screen content. Starting price is $999 with pre-orders beginning September 13.',
        'source_name': 'The Verge',
        'category_slug': 'technology',
        'image_url': 'https://picsum.photos/seed/iphone16/800/400',
    },
    {
        'title': 'Tata Group Acquires Air India-Vistara Merger Complete, New Identity Revealed',
        'short_description': 'The Tata Group completed its Air India-Vistara merger, creating India\'s largest private airline with 218 aircraft and 42 international destinations. The merged entity unveiled its new brand identity "Air India" with Maharaja logo redesigned. The airline targets profitability by 2026 with a ₹15,000 crore investment plan.',
        'source_name': 'Business Standard',
        'category_slug': 'business',
        'image_url': 'https://picsum.photos/seed/airindia/800/400',
    },
    {
        'title': 'Scientists Discover Potential Cure for Type 1 Diabetes Using Stem Cell Therapy',
        'short_description': 'Researchers at Harvard Medical School achieved a breakthrough in Type 1 diabetes treatment by engineering stem cells that produce insulin-secreting beta cells. In clinical trials, 12 of 17 patients achieved insulin independence within 90 days. The FDA has granted Breakthrough Therapy designation for accelerated review.',
        'source_name': 'Nature Medicine',
        'category_slug': 'health',
        'image_url': 'https://picsum.photos/seed/diabetes-cure/800/400',
    },
    {
        'title': 'PM Modi Inaugurates World\'s Longest Railway Tunnel in J&K, Cuts Travel Time by 3 Hours',
        'short_description': 'Prime Minister Modi inaugurated the Banihal-Katra railway tunnel spanning 48.1 km, making it the world\'s longest railway tunnel, surpassing Switzerland\'s Gotthard. The project connects Jammu to Srinagar by rail for the first time, reducing travel time from 8 to 5 hours and boosting the region\'s economy.',
        'source_name': 'PIB India',
        'category_slug': 'india',
        'image_url': 'https://picsum.photos/seed/railway-tunnel/800/400',
    },
    {
        'title': 'Ranveer Singh, Deepika Padukone Announce Pregnancy on Instagram, Break All Records',
        'short_description': 'Bollywood power couple Ranveer Singh and Deepika Padukone announced their first pregnancy via Instagram, garnering 20 million likes within 24 hours — the most liked Indian celebrity post ever. The couple, married since 2018, thanked fans for their love while requesting privacy during this personal milestone.',
        'source_name': 'Bollywood Hungama',
        'category_slug': 'entertainment',
        'image_url': 'https://picsum.photos/seed/bollywood-couple/800/400',
    },
    {
        'title': 'Tesla Cybertruck Launches in India at ₹85 Lakh, Pre-Bookings Exceed 50,000 in 24 Hours',
        'short_description': 'Tesla officially launched the Cybertruck in India at a starting price of ₹85 lakh, with deliveries beginning Q2 2025. The electric pickup received over 50,000 pre-bookings within 24 hours despite skepticism about its polarizing design. Tesla plans 10 Supercharger stations across Mumbai, Delhi, and Bangalore by launch.',
        'source_name': 'Autocar India',
        'category_slug': 'automobile',
        'image_url': 'https://picsum.photos/seed/cybertruck-india/800/400',
    },
    {
        'title': 'Russia-Ukraine War: Zelensky Signs Historic Ceasefire Agreement in Geneva',
        'short_description': 'Ukrainian President Zelensky and Russian Foreign Minister Lavrov signed a 90-day ceasefire agreement in Geneva brokered by Saudi Arabia and Turkey. The deal pauses fighting along current front lines while allowing humanitarian corridors. NATO and EU cautiously welcomed the development but warned of implementation challenges.',
        'source_name': 'Reuters',
        'category_slug': 'world',
        'image_url': 'https://picsum.photos/seed/ukraine-ceasefire/800/400',
        'is_featured': True,
    },
    {
        'title': 'India Becomes World\'s 3rd Largest Economy, Overtakes Japan at $4.5 Trillion GDP',
        'short_description': 'India surpassed Japan to become the world\'s third largest economy with a GDP of $4.5 trillion at current market prices, according to World Bank data. Only the United States ($27T) and China ($18T) rank higher. Finance Minister Sitharaman projected India reaching $7 trillion by 2030 at current growth rates.',
        'source_name': 'World Bank',
        'category_slug': 'india',
        'image_url': 'https://picsum.photos/seed/india-economy/800/400',
    },
    {
        'title': 'Neeraj Chopra Wins Gold at Paris Olympics with 92.97m World Record Javelin Throw',
        'short_description': 'India\'s Neeraj Chopra created history at the Paris Olympics by throwing the javelin 92.97m — a new world record — winning gold and becoming the first Indian to defend an Olympic athletics title. His throw surpassed the previous record of 90.61m, sparking celebrations across India.',
        'source_name': 'Olympics.com',
        'category_slug': 'sports',
        'image_url': 'https://picsum.photos/seed/neeraj-gold/800/400',
    },
    {
        'title': 'Zomato Acquires Blinkit for ₹4,447 Crore in All-Stock Deal, Targets Quick Commerce',
        'short_description': 'Food delivery giant Zomato announced acquisition of quick commerce platform Blinkit in an all-stock deal valued at ₹4,447 crore. The deal positions Zomato to compete with Swiggy Instamart and JioMart in the rapidly growing 10-minute grocery delivery market, which is expected to reach ₹45,000 crore by 2025.',
        'source_name': 'Mint',
        'category_slug': 'business',
        'image_url': 'https://picsum.photos/seed/zomato-blinkit/800/400',
    },
    {
        'title': 'Bollywood Film \'Kalki 2898 AD\' Breaks Box Office Records, Earns ₹500 Crore Globally',
        'short_description': 'Prabhas and Deepika Padukone starrer \'Kalki 2898 AD\' shattered box office records, earning ₹500 crore globally in its opening weekend — the highest for any Indian film. Director Nag Ashwin\'s sci-fi epic blending Hindu mythology with futuristic themes has been hailed as a milestone in Indian cinema.',
        'source_name': 'Box Office India',
        'category_slug': 'entertainment',
        'image_url': 'https://picsum.photos/seed/kalki-film/800/400',
    },
    {
        'title': 'Scientists Confirm Detection of Gravitational Waves from Neutron Star Collision 130 Million Light Years Away',
        'short_description': 'The LIGO-Virgo-KAGRA collaboration confirmed detection of gravitational waves from a binary neutron star merger 130 million light years away. The event, designated GW230529, also produced a kilonova that astronomers observed for the first time with the James Webb Space Telescope, confirming theories of heavy element formation.',
        'source_name': 'NASA JPL',
        'category_slug': 'science',
        'image_url': 'https://picsum.photos/seed/gravitational-waves/800/400',
    },
    {
        'title': 'Ananya Panday, Aditya Roy Kapur Officially Confirm Relationship at Ambani Wedding',
        'short_description': 'Actors Ananya Panday and Aditya Roy Kapur made their relationship official at Anant Ambani\'s wedding in Mumbai, making their first public appearance as a couple. The duo posed for photographs together and were spotted dancing, putting months of speculation to rest. Both are currently filming separate upcoming projects.',
        'source_name': 'Pinkvilla',
        'category_slug': 'entertainment',
        'image_url': 'https://picsum.photos/seed/bollywood-couple2/800/400',
    },
    {
        'title': 'Maruti Suzuki Unveils \'Wagon R Electric\' at ₹8.5 Lakh, Targets Mass Market EV Adoption',
        'short_description': 'Maruti Suzuki unveiled the electric version of India\'s bestselling Wagon R at ₹8.5 lakh, targeting mass EV adoption. The car offers a 300km range per charge and charges to 80% in 35 minutes. Maruti plans to produce 200,000 units annually using its Gujarat plant with a battery assembly line from Toyota.',
        'source_name': 'Autocar India',
        'category_slug': 'automobile',
        'image_url': 'https://picsum.photos/seed/wagon-r-ev/800/400',
    },
    {
        'title': 'WHO Declares End of COVID-19 Global Health Emergency After 4 Years',
        'short_description': 'The World Health Organization officially ended the COVID-19 global health emergency designation after four years, citing declining cases, high global immunity levels, and reduced mortality rates. WHO Director-General Tedros called it "a moment of hope" while warning nations to maintain surveillance systems for future variants.',
        'source_name': 'WHO',
        'category_slug': 'health',
        'image_url': 'https://picsum.photos/seed/covid-end/800/400',
    },
]


class Command(BaseCommand):
    help = 'Seed the database with sample categories and articles'

    def add_arguments(self, parser):
        parser.add_argument('--clear', action='store_true', help='Clear existing data before seeding')

    def handle(self, *args, **options):
        if options['clear']:
            Article.objects.all().delete()
            Category.objects.all().delete()
            self.stdout.write(self.style.WARNING('Cleared existing data'))

        # Create categories
        self.stdout.write('Creating categories...')
        category_map = {}
        for cat_data in CATEGORIES:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            category_map[cat_data['slug']] = cat
            status = '✓ Created' if created else '→ Exists'
            self.stdout.write(f'  {status}: {cat.name}')

        # Create superuser if not exists
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@inshorts.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('  ✓ Created admin user (admin/admin123)'))

        # Create articles
        self.stdout.write('\nCreating articles...')
        base_time = timezone.now()
        for i, article_data in enumerate(SAMPLE_ARTICLES):
            cat_slug = article_data.pop('category_slug')
            category = category_map.get(cat_slug)
            article_data['category'] = category
            article_data['published_at'] = base_time - timedelta(hours=i * 2)
            article_data['views'] = random.randint(100, 50000)
            article_data['full_content'] = article_data['short_description'] + ' ' * 5 + (
                'This is the full detailed content of the article. It contains more information about the topic, '
                'background context, expert opinions, and analysis that goes beyond the 60-word summary. '
                'Readers can click "Read More" to see this extended content along with the original source link.'
            )
            article, created = Article.objects.get_or_create(
                title=article_data['title'],
                defaults=article_data
            )
            status = '✓' if created else '→'
            self.stdout.write(f'  {status} {article.title[:60]}...')

        self.stdout.write(self.style.SUCCESS(f'\n✅ Seeding complete! {len(SAMPLE_ARTICLES)} articles created.'))
        self.stdout.write(self.style.SUCCESS('   Admin: http://localhost:8000/admin (admin/admin123)'))
