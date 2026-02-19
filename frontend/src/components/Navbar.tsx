import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Command } from 'lucide-react';

const Navbar: React.FC = () => {
    const location = useLocation();

    return (
        <nav className="w-full h-16 bg-discord-bg-primary border-b border-discord-border flex items-center justify-between px-6 fixed top-0 left-0 z-50">
            <Link to="/" className="flex items-center gap-2 hover:opacity-80 transition-opacity">
                <div className="w-8 h-8 rounded-lg bg-discord-accent flex items-center justify-center">
                    <Command className="text-white w-5 h-5" />
                </div>
                <span className="text-xl font-bold text-white tracking-tight">Graphly</span>
            </Link>

            <div className="flex items-center gap-4">
                <a
                    href="https://github.com"
                    target="_blank"
                    rel="noreferrer"
                    className="text-discord-text-muted hover:text-white transition-colors text-sm font-medium"
                >
                    GitHub
                </a>
                {location.pathname !== '/dashboard' && (
                    <Link
                        to="/dashboard"
                        className="bg-discord-accent hover:bg-opacity-90 text-white px-4 py-2 rounded-md text-sm font-medium transition-all"
                    >
                        Launch App
                    </Link>
                )}
            </div>
        </nav>
    );
};

export default Navbar;
