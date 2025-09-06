from datetime import datetime

def generate_astrology_report(report_type, user_data):
    """Generate astrology report content based on type and user data"""
    
    base_info = f"""
    <h2>Personalized {report_type.replace('_', ' ').title()} Report</h2>
    <h3>For: {user_data.get('full_name', 'User')}</h3>
    
    <h4>Birth Details:</h4>
    <ul>
        <li><strong>Date of Birth:</strong> {user_data.get('date_of_birth', 'Not provided')}</li>
        <li><strong>Time of Birth:</strong> {user_data.get('time_of_birth', 'Not provided')}</li>
        <li><strong>Place of Birth:</strong> {user_data.get('place_of_birth', 'Not provided')}</li>
    </ul>
    """
    
    if report_type == 'birth_chart':
        return base_info + """
        <h4>Birth Chart Analysis:</h4>
        <p><strong>Sun Sign:</strong> Your core personality and life purpose</p>
        <p><strong>Moon Sign:</strong> Your emotional nature and inner self</p>
        <p><strong>Rising Sign:</strong> How others perceive you and your approach to life</p>
        
        <h5>Planetary Positions:</h5>
        <ul>
            <li><strong>Mercury:</strong> Communication style and thinking patterns</li>
            <li><strong>Venus:</strong> Love, relationships, and aesthetic preferences</li>
            <li><strong>Mars:</strong> Energy, ambition, and drive</li>
            <li><strong>Jupiter:</strong> Wisdom, growth, and opportunities</li>
            <li><strong>Saturn:</strong> Discipline, challenges, and life lessons</li>
        </ul>
        
        <h5>Key Insights:</h5>
        <p>Your birth chart reveals unique patterns that influence your personality, 
        relationships, and life path. The positions of planets at your birth time 
        create a cosmic blueprint that guides your journey.</p>
        """
    
    elif report_type == 'daily':
        return base_info + f"""
        <h4>Today's Horoscope - {datetime.now().strftime('%B %d, %Y')}</h4>
        
        <h5>General Overview:</h5>
        <p>Today brings opportunities for growth and positive changes. 
        The planetary alignments favor communication and creative expression.</p>
        
        <h5>Key Areas of Focus:</h5>
        <ul>
            <li><strong>Career:</strong> Good day for networking and professional discussions</li>
            <li><strong>Relationships:</strong> Express your feelings openly and honestly</li>
            <li><strong>Health:</strong> Focus on mental well-being and stress management</li>
            <li><strong>Finances:</strong> Avoid major financial decisions today</li>
        </ul>
        
        <h5>Lucky Elements:</h5>
        <ul>
            <li><strong>Lucky Numbers:</strong> 3, 7, 15, 22</li>
            <li><strong>Lucky Colors:</strong> Blue, Green</li>
            <li><strong>Best Time:</strong> 10:00 AM - 2:00 PM</li>
        </ul>
        """
    
    elif report_type == 'weekly':
        return base_info + """
        <h4>This Week's Forecast</h4>
        
        <h5>Weekly Overview:</h5>
        <p>This week brings a mix of challenges and opportunities. 
        Focus on balance and patience as planetary movements create dynamic energy.</p>
        
        <h5>Day-by-Day Guidance:</h5>
        <ul>
            <li><strong>Monday-Tuesday:</strong> Start the week with clear intentions</li>
            <li><strong>Wednesday-Thursday:</strong> Peak energy for important decisions</li>
            <li><strong>Friday-Weekend:</strong> Time for relaxation and social connections</li>
        </ul>
        
        <h5>Key Themes:</h5>
        <ul>
            <li>Communication and clarity</li>
            <li>Professional advancement opportunities</li>
            <li>Relationship harmony</li>
            <li>Creative inspiration</li>
        </ul>
        """
    
    elif report_type == 'monthly':
        return base_info + f"""
        <h4>Monthly Horoscope - {datetime.now().strftime('%B %Y')}</h4>
        
        <h5>Monthly Overview:</h5>
        <p>This month emphasizes transformation and new beginnings. 
        Major planetary transits bring opportunities for personal and professional growth.</p>
        
        <h5>Key Planetary Influences:</h5>
        <ul>
            <li><strong>New Moon:</strong> Perfect time for setting new intentions</li>
            <li><strong>Full Moon:</strong> Culmination of projects and emotional clarity</li>
            <li><strong>Mercury Transit:</strong> Enhanced communication and learning</li>
            <li><strong>Venus Influence:</strong> Positive energy for relationships</li>
        </ul>
        
        <h5>Monthly Focus Areas:</h5>
        <ul>
            <li><strong>Career:</strong> Advancement opportunities and recognition</li>
            <li><strong>Love:</strong> Deepening connections and new relationships</li>
            <li><strong>Health:</strong> Focus on holistic wellness</li>
            <li><strong>Finances:</strong> Conservative approach recommended</li>
        </ul>
        
        <h5>Important Dates:</h5>
        <p>Pay special attention to the middle of the month when 
        planetary alignments create powerful energy for manifestation.</p>
        """
    
    elif report_type == 'compatibility':
        return base_info + """
        <h4>Compatibility Analysis</h4>
        
        <h5>Relationship Dynamics:</h5>
        <p>This report analyzes the cosmic compatibility between two individuals 
        based on their birth charts and planetary positions.</p>
        
        <h5>Key Compatibility Factors:</h5>
        <ul>
            <li><strong>Emotional Connection:</strong> Moon sign compatibility</li>
            <li><strong>Communication Style:</strong> Mercury aspects</li>
            <li><strong>Love Language:</strong> Venus placements</li>
            <li><strong>Life Goals:</strong> Sun sign harmony</li>
        </ul>
        
        <h5>Strengths & Challenges:</h5>
        <p>Every relationship has unique dynamics. Understanding your cosmic 
        compatibility helps navigate challenges and enhance strengths.</p>
        
        <h5>Recommendations:</h5>
        <ul>
            <li>Focus on open communication</li>
            <li>Respect individual differences</li>
            <li>Celebrate shared values</li>
            <li>Work together on common goals</li>
        </ul>
        """
    
    return base_info + """
    <h4>General Astrological Guidance</h4>
    <p>Your unique birth chart holds the keys to understanding your personality, 
    relationships, and life purpose. Use this guidance as a tool for self-reflection 
    and personal growth.</p>
    
    <p><em>Remember: Astrology provides insights and guidance, but you have the 
    power to shape your own destiny through conscious choices and actions.</em></p>
    """
