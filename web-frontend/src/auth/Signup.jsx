import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Signup() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const { signUp } = useAuth();
  const navigate = useNavigate();


  const handleSignup = async (e) => {
    e.preventDefault();
    const { data, error } = await signUp({
      email,
      password,
    });

    if (error) {
      alert(error.message);
      return;
    }

    alert("Signup successful");
    // navigate("/login"); // Usually redirect to login or dashboard depending on flow
    navigate("/dashboard");
    console.log("User:", data.user);
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-primary to-secondary">
      <div className="w-[440px] bg-white/90 backdrop-blur rounded-2xl shadow-2xl p-8">

        <h2 className="text-3xl font-bold text-center text-primary mb-2">
          Create Account
        </h2>
        <p className="text-center text-gray-500 mb-6">
          Start analyzing equipment data
        </p>

        <form onSubmit={handleSignup} className="space-y-5">


          <input
            type="email"
            placeholder="Email"
            className="w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-secondary outline-none"
            onChange={(e) => setEmail(e.target.value)}
            required
          />

          <input
            type="password"
            placeholder="Password"
            className="w-full px-4 py-3 rounded-lg border focus:ring-2 focus:ring-secondary outline-none"
            onChange={(e) => setPassword(e.target.value)}
            required
          />

          <button className="w-full bg-accent hover:bg-green-600 text-white py-3 rounded-lg font-semibold transition">
            Create Account
          </button>
        </form>

        <p className="text-center text-sm text-gray-600 mt-6">
          Already have an account?{" "}
          <Link to="/login" className="text-secondary font-semibold hover:underline">
            Login
          </Link>
        </p>
      </div>
    </div>
  );
}
