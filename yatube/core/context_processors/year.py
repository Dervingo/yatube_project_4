from datetime import datetime

def year(request):
    now_date = datetime.now().strftime('%Y')
    return {
        'year': now_date,
    }