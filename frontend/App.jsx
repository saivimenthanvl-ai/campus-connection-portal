import {Studentlist} from '../students.jsx';
import {accounts} from '../backend/accounts';
import {courses} from '../backend/courses';
import {useState, useEffect} from 'react';

const StudentsPage = () => {
    const [students, setStudents] = useState([]);
    return (
        students.page("Access denied")
    )
}

const TeachersPage = () => {
    const [teachers, setTeachers] = useState([]);
    return (
        teachers.page("Access denied")
    )
}

const AdminPage = () => {
    const [admin, setAdmin] = useState([]);
    return (
        admin.page("Access Denied")
    )
}

return page("Access accepted")