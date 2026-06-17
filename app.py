import sys
import subprocess

# Auto-installer block to handle system environment desync and missing dependencies
dependencies = {
    "segno": "segno",
    "webrtcvad": "webrtcvad-wheels"  # Using wheels version for hassle-free Windows installation
}

for module_name, pip_package in dependencies.items():
    try:
        __import__(module_name)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pip_package])

import streamlit as st

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen

from src.components.dialog_auto_enroll import auto_enroll_dialog


def main():
    st.set_page_config(
        page_title='SnapClass - Making Attendance faster using AI',
        page_icon="https://i.ibb.co/YTYGn5qV/logo.png"
    )
    
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    # Handle app routing based on current login status
    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()
        
        case None:
            home_screen()

    # URL parameter processing for direct student enrollment invitations
    join_code = st.query_params.get('join-code')
    if join_code:
        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()
        if st.session_state.get('is_logged_in') and st.session_state.get('user_role') == 'student':
            auto_enroll_dialog(join_code)


if __name__ == "__main__":
    main()