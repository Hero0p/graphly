import React from 'react';
import { Link2 } from 'lucide-react';

interface UrlInputProps {
    url: string;
    onChange: (url: string) => void;
    onSubmit: () => void;
    isLoading: boolean;
}

const UrlInput: React.FC<UrlInputProps> = ({ url, onChange, onSubmit, isLoading }) => {
    return (
        <div className="flex flex-col gap-2">
            <label className="text-xs font-bold text-discord-text-muted uppercase tracking-wider">
                Source URL
            </label>
            <div className="flex gap-2">
                <div className="relative flex-1">
                    <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                        <Link2 className="h-4 w-4 text-discord-text-muted" />
                    </div>
                    <input
                        type="url"
                        className="block w-full pl-10 pr-3 py-2 border border-discord-bg-primary rounded-md leading-5 bg-discord-bg-primary text-discord-text-primary placeholder-discord-text-muted focus:outline-none focus:ring-2 focus:ring-discord-accent focus:border-discord-accent sm:text-sm transition-all"
                        placeholder="https://example.com/article"
                        value={url}
                        onChange={(e) => onChange(e.target.value)}
                        onKeyDown={(e) => e.key === 'Enter' && onSubmit()}
                        disabled={isLoading}
                    />
                </div>
            </div>
        </div>
    );
};

export default UrlInput;
