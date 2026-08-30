import requests


def get_heat_data(api_key: str, coordinates: list, start_date: str, start_time: str) -> dict:
    """
    جلب بيانات الحرارة من FortyGuard API لمنطقة وتاريخ محددين.
    """
    url = "https://api.fortyguard.com/v1/heatmap"
    headers = {
        "api-key": api_key,
        "Content-Type": "application/json"
    }

    payload = {
        "polygon_aoi": {
            "type": "FeatureCollection",
            "features": [
                {
                    "type": "Feature",
                    "properties": {},
                    "geometry": {
                        "type": "Polygon",
                        "coordinates": [coordinates]
                    }
                }
            ]
        },
        "date_time": {
            "start_date": start_date,
            "start_time": start_time,
            "filter_type": 1
        },
        "granularity": 100
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"[Error] فشل الاتصال بالخدمة: {e}")
        return {}


def analyze_heat_risk(temp_celsius: float) -> dict:
    """
    تحليل مستوى الخطر الصحي وتوليد التوصيات بناءً على درجة الحرارة.
    """
    if temp_celsius < 30.0:
        return {
            "risk_level": "Low",
            "status": "آمن",
            "recommendation": "الأجواء مناسبة للأنشطة الخارجية الاعتيادية."
        }
    elif 30.0 <= temp_celsius < 38.0:
        return {
            "risk_level": "Moderate",
            "status": "تنبيه (معتدل)",
            "recommendation": "يرجى شرب كميات كافية من الماء وتجنب التعرض المباشر للشمس في أوقات الذروة."
        }
    else:
        return {
            "risk_level": "High",
            "status": "خطر إجهاد حراري عالي",
            "recommendation": "تحذير: تجنب العمل الميداني أو الأنشطة الشاقة وتواجد في مناطق مكيفة."
        }


# ---------------------------------------------------------
# التشغيل والتجربة
# ---------------------------------------------------------
if __name__ == "__main__":
    # استبدلي القيمة بمفتاح API الخاص بك عند التشغيل
    API_KEY = "YOUR_API_KEY"

    # إحداثيات المنطقة المستهدفة
    AOI_BOUNDS = [
        [-74.0170, 40.7050],
        [-74.0030, 40.7050],
        [-74.0030, 40.7180],
        [-74.0170, 40.7180],
        [-74.0170, 40.7050]
    ]

    print("--- جاري طلب البيانات من FortyGuard ---")
    data = get_heat_data(
        api_key=API_KEY,
        coordinates=AOI_BOUNDS,
        start_date="2024-07-15",
        start_time="14:00"
    )

    if data:
        print("تم استلام البيانات بنجاح!")
        # مثال لتطبيق التحليل الصحي
        sample_temperature = 39.5
        risk_info = analyze_heat_risk(sample_temperature)

        print("\n--- نتائج تقييم الأثر الصحي (Heat-Health Safeguard) ---")
        print(f"درجة الحرارة: {sample_temperature}°C")
        print(f"مستوى الخطر: {risk_info['status']}")
        print(f"التوصية الصحية: {risk_info['recommendation']}")
