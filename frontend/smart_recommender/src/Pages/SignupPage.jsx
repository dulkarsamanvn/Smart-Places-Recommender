import { Eye, EyeOff, Home,Mail,Lock,WholeWord  } from 'lucide-react'
import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import toast from 'react-hot-toast';


function SignupPage() {
    const [username,setUsername] = useState('')
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [showPassword, setShowPassword] = useState(false);

    const navigate = useNavigate()

    const handleSubmit = async()=> {
        const res = await  axios.post("http://127.0.0.1:8000/auth/signup",{username,email,password})
        console.log("res",res)
        toast.success("Account Created Successfully")
    }
    return (
        <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-violet-100 to-gray-200 p-4">
        <div className="w-full max-w-md">
            {/* Logo and Title */}
            <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-16 h-16 rounded-full mb-4" style={{ backgroundColor: '#777C6D' }}>
                <Home className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-4xl font-bold text-gray-800 mb-2">Smart Place Recommender</h1>
            <p className="text-gray-600">Know the place with your MOOD</p>
            </div>

            {/* Signup Card */}
            <div className="bg-white rounded-2xl shadow-xl p-8">
            <h2 className="text-2xl font-semibold text-gray-800 mb-6 text-center">
                Signup
            </h2>
            
            <div className="space-y-5">
                {/* Username Input */}
                <div>
                <label htmlFor="text" className="block text-sm font-medium text-gray-700 mb-2">
                    User Name
                </label>
                <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <WholeWord className="h-5 w-5 text-gray-400" />
                    </div>
                    <input
                    id="username"
                    type="username"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    className="block w-full pl-10 pr-3 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-opacity-50 focus:border-transparent outline-none transition"
                    style={{ focusRing: '#777C6D' }}
                    placeholder="username"
                    />
                </div>
                </div>
                
                {/* Email Input */}
                <div>
                <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-2">
                    Email Address
                </label>
                <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <Mail className="h-5 w-5 text-gray-400" />
                    </div>
                    <input
                    id="email"
                    type="email"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    className="block w-full pl-10 pr-3 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-opacity-50 focus:border-transparent outline-none transition"
                    style={{ focusRing: '#777C6D' }}
                    placeholder="you@example.com"
                    />
                </div>
                </div>

                {/* Password Input */}
                <div>
                <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-2">
                    Password
                </label>
                <div className="relative">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <Lock className="h-5 w-5 text-gray-400" />
                    </div>
                    <input
                    id="password"
                    type={showPassword ? 'text' : 'password'}
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    className="block w-full pl-10 pr-10 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-opacity-50 focus:border-transparent outline-none transition"
                    placeholder="••••••••"
                    />
                    <button
                    type="button"
                    onClick={() => setShowPassword(!showPassword)}
                    className="absolute inset-y-0 right-0 pr-3 flex items-center"
                    >
                    {showPassword ? (
                        <EyeOff className="h-5 w-5 text-gray-400 hover:text-gray-600" />
                    ) : (
                        <Eye className="h-5 w-5 text-gray-400 hover:text-gray-600" />
                    )}
                    </button>
                </div>
                </div>

                {/* Remember Me & Forgot Password */}
                <div className="flex items-center justify-between">
                <button className="text-sm font-medium hover:underline" style={{ color: '#777C6D' }}>
                    Forgot password?
                </button>
                </div>

                {/* Login Button */}
                <button
                onClick={handleSubmit}
                className="w-full py-3 px-4 rounded-lg text-white font-medium shadow-lg hover:shadow-xl transform hover:-translate-y-0.5 transition-all duration-200"
                style={{ backgroundColor: '#777C6D' }}
                >
                Sign Up
                </button>
            </div>

            {/* Sign Up Link */}
            <p className="text-center text-sm text-gray-600 mt-6">
                Already have an account?{' '}
                <button onClick={()=>navigate('/login')} className="font-medium hover:underline" style={{ color: '#777C6D' }}>
                Sign In
                </button>
            </p>
            </div>

            {/* Footer */}
            <p className="text-center text-xs text-gray-500 mt-6">
            © 2025 WeepStay. All rights reserved.
            </p>
        </div>
        </div>
    )
}

export default SignupPage
