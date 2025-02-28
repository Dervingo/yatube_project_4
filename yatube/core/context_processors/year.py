from datetime import datetime

def year(request):
    now_date = datetime.now()
    return {
        'year': now_date,
    }