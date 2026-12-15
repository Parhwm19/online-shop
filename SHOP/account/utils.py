from kavenegar import KavenegarAPI

def send_otp_code(phone_number, code):
    try:
        api = KavenegarAPI('793049********************************6B3D')
        params = {
            'sender' : '2000660110',
            'receptor': f'{phone_number}',
            'message' :f'You Code: {code}' }
        response = api.sms_send(params)
    except Exception as e:
        print(e)
