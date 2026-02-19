import React from 'react';
import { Link } from 'react-router-dom';
import { ArrowRight, Share2, Search, Download } from 'lucide-react';
import Navbar from '../components/Navbar';

const LandingPage: React.FC = () => {
    return (
        <div className="min-h-screen bg-discord-bg-primary text-white overflow-hidden">
            <Navbar />

            {/* Hero Section */}
            <section className="relative pt-32 pb-20 px-6 flex flex-col items-center text-center z-10">
                <div className="absolute top-0 left-0 w-full h-full overflow-hidden -z-10">
                    <div className="absolute top-[20%] left-[20%] w-96 h-96 bg-discord-accent opacity-20 blur-[128px] rounded-full animate-pulse"></div>
                    <div className="absolute bottom-[20%] right-[20%] w-96 h-96 bg-purple-600 opacity-20 blur-[128px] rounded-full animate-pulse delay-1000"></div>
                </div>

                <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight mb-6 bg-clip-text text-transparent bg-gradient-to-r from-white to-gray-400">
                    Transform Unstructured Text <br />
                    into <span className="text-discord-accent">Knowledge Graphs</span>
                </h1>

                <p className="text-xl text-discord-text-muted max-w-2xl mb-10 leading-relaxed">
                    Graphly automatically extracts entities and relationships from any URL or text,
                    converting them into interactive, explorable visualizations in seconds.
                </p>

                <Link
                    to="/dashboard"
                    className="group flex items-center gap-2 bg-discord-accent hover:bg-opacity-90 text-white px-8 py-4 rounded-full text-lg font-bold transition-all transform hover:scale-105 shadow-xl hover:shadow-2xl hover:shadow-discord-accent/20"
                >
                    Try Now - It's Free
                    <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
                </Link>
            </section>

            {/* Features Section */}
            <section className="py-20 px-6 bg-discord-bg-secondary/50">
                <div className="max-w-6xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-8">
                    <FeatureCard
                        icon={<Search className="w-8 h-8 text-discord-accent" />}
                        title="Extract Entities"
                        description="Advanced NLP algorithms identify key people, places, organizations, and concepts from your text."
                    />
                    <FeatureCard
                        icon={<Share2 className="w-8 h-8 text-green-500" />}
                        title="Visualize Relationships"
                        description="See how everything connects with interactive, force-directed graph layouts powered by Cytoscape."
                    />
                    <FeatureCard
                        icon={<Download className="w-8 h-8 text-yellow-500" />}
                        title="Export Data"
                        description="Download your knowledge graph as JSON or high-quality PNG images for your reports."
                    />
                </div>
            </section>

            {/* Footer */}
            <footer className="py-10 text-center text-discord-text-muted border-t border-discord-border bg-discord-bg-primary">
                <p>&copy; {new Date().getFullYear()} Graphly. Built for modern knowledge workers.</p>
            </footer>
        </div>
    );
};

const FeatureCard: React.FC<{ icon: React.ReactNode, title: string, description: string }> = ({ icon, title, description }) => {
    return (
        <div className="bg-discord-bg-card p-8 rounded-2xl hover:bg-opacity-80 transition-all border border-transparent hover:border-discord-border">
            <div className="mb-4 bg-discord-bg-primary w-16 h-16 rounded-xl flex items-center justify-center">
                {icon}
            </div>
            <h3 className="text-xl font-bold mb-3">{title}</h3>
            <p className="text-discord-text-muted leading-relaxed">
                {description}
            </p>
        </div>
    )
}

export default LandingPage;
