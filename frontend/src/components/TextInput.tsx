import React from 'react';
import { FileText } from 'lucide-react';

interface TextInputProps {
    text: string;
    onChange: (text: string) => void;
    isLoading: boolean;
}

const TextInput: React.FC<TextInputProps> = ({ text, onChange, isLoading }) => {
    return (
        <div className="flex flex-col gap-2 h-full">
            <label className="text-xs font-bold text-discord-text-muted uppercase tracking-wider flex items-center gap-2">
                <FileText className="w-3 h-3" />
                Raw Text Content
            </label>
            <textarea
                className="flex-1 w-full p-3 border border-discord-bg-primary rounded-md bg-discord-bg-primary text-discord-text-primary placeholder-discord-text-muted focus:outline-none focus:ring-2 focus:ring-discord-accent focus:border-discord-accent sm:text-sm resize-none transition-all font-mono text-xs"
                placeholder="Paste your text here to extract knowledge graph..."
                value={text}
                onChange={(e) => onChange(e.target.value)}
                disabled={isLoading}
            />
        </div>
    );
};

export default TextInput;
