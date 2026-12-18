def title_style(title, icon = '🍕'):
    return f"""
        <div style='
            font-size: 3em;
            font-family: Courier New, monospace;
            font-weight: bold;
            text-align: center;
        '>
           <marquee>{title}{icon}</marquee>
        </div>
    """

def kpi_style(label, value):
    return f"""
        <div style='
            text-align: center; 
            margin: 20px 0;
            border-left: 3px solid #fff000;
            border-top-left-radius: 5px;
            border-bottom-left-radius: 5px'>
            <div style='font-size: 1em;'>
                {label}
            </div>
            <div style='font-weight: bold; font-size: 1.3em;'>
                {value}
            </div>
        </div>
    """