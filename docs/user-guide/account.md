# Creating an Account

Learn how to create and manage your account in the Ximelagatran Drug Information System.

## Registration

1. Navigate to the signup page at `/signup`
2. Fill in the required information:
   - **Username**: A unique identifier (3-50 characters)
   - **Email**: A valid email address
   - **Password**: At least 8 characters recommended
   - **Full Name**: Optional display name
3. Click "Create Account"

## Login

1. Go to the login page at `/login`
2. Enter your username and password
3. Click "Login"

Your session will be maintained via JWT token stored in the browser's localStorage.

## Logout

Click the "Logout" link in the navigation bar to end your session. This will remove your access token from localStorage.

## Account Security

- Use a strong, unique password
- Never share your login credentials
- Logout when using shared computers
