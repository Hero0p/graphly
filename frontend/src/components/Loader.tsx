import React from 'react';
import { Loader2 } from 'lucide-react';

const Loader: React.FC = () => {
    return (
        <div className="flex items-center justify-center w-full h-full min-h-[200px]">
            <div className="flex flex-col items-center gap-2">
                <Loader2 className="w-8 h-8 text-discord-accent animate-spin" />
                <span className="text-discord-text-muted text-sm animate-pulse">Processing...</span>
            </div>
        </div>
    );
};

export default Loader;
