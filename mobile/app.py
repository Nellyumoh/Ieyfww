import flet as ft
import httpx

API_URL = "https://ieyfww-api.onrender.com"

def main(page: ft.Page):
    page.title = "IEYFWW"
    page.bgcolor = "#0B6E4F"
    page.padding = 30
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # UI Elements
    title = ft.Text("IEYFWW", size=40, weight=ft.FontWeight.BOLD, color="white")
    subtitle = ft.Text("Ikot Ese Youth Foundation Worldwide", color="#FFC107", size=14)
    
    email_input = ft.TextField(
        label="Email Address (e.g. test@gmail.com)", 
        border_color="#FFC107",
        color="white",
        label_style=ft.TextStyle(color="white")
    )
    
    otp_input = ft.TextField(
        label="Enter OTP Code", 
        border_color="#FFC107",
        color="white",
        label_style=ft.TextStyle(color="white"),
        visible=False
    )
    
    status_text = ft.Text("", color="red", size=14)

    def send_otp_click(e):
        status_text.value = "Sending OTP..."
        status_text.color = "white"
        page.update()
        
        try:
            response = httpx.post(f"{API_URL}/auth/send-otp", json={"email": email_input.value}, timeout=60.0)
            
            if response.status_code == 200:
                status_text.value = "OTP Sent! Check your email inbox."
                status_text.color = "white"
                otp_input.visible = True
                send_btn.visible = False
                verify_btn.visible = True
            else:
                status_text.value = response.json().get("detail", "Error sending OTP")
                status_text.color = "red"
        except Exception as ex:
            status_text.value = f"Connection error: {ex}"
            status_text.color = "red"
        page.update()

    def verify_otp_click(e):
        status_text.value = "Verifying..."
        status_text.color = "white"
        page.update()
        
        try:
            response = httpx.post(f"{API_URL}/auth/verify-otp", json={
                "email": email_input.value,
                "token": otp_input.value
            }, timeout=60.0)
            
            if response.status_code == 200:
                status_text.value = "Login Successful! Welcome to IEYFWW."
                status_text.color = "#FFC107"
            else:
                status_text.value = response.json().get("detail", "Invalid OTP")
                status_text.color = "red"
        except Exception as ex:
            status_text.value = f"Connection error: {ex}"
            status_text.color = "red"
        page.update()

    send_btn = ft.Button("Send OTP", on_click=send_otp_click, bgcolor="#FFC107", color="#0B6E4F", width=200)
    verify_btn = ft.Button("Verify OTP", on_click=verify_otp_click, bgcolor="#FFC107", color="#0B6E4F", width=200, visible=False)

    page.add(
        ft.Column([
            title,
            subtitle,
            ft.Divider(height=40, color="transparent"),
            email_input,
            send_btn,
            otp_input,
            verify_btn,
            status_text
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
    )

ft.run(main)
