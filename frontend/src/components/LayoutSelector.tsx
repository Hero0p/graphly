import React from 'react';
import { Grid, Share2, Circle, GitBranch, Binary } from 'lucide-react';

interface LayoutSelectorProps {
    currentLayout: string;
    onLayoutChange: (layout: string) => void;
}

const layouts = [
    { id: 'cose', label: 'Force', icon: GitBranch },
    { id: 'grid', label: 'Grid', icon: Grid },
    { id: 'circle', label: 'Circle', icon: Circle },
    { id: 'concentric', label: 'Concentric', icon: Share2 },
    { id: 'breadthfirst', label: 'Tree', icon: Binary },
];

const LayoutSelector: React.FC<LayoutSelectorProps> = ({ currentLayout, onLayoutChange }) => {
    return (
        <div className="flex flex-col gap-2">
            <label className="text-xs font-bold text-discord-text-muted uppercase tracking-wider">
                Graph Layout
            </label>
            <div className="grid grid-cols-2 gap-2">
                {layouts.map((layout) => {
                    const Icon = layout.icon;
                    return (
                        <button
                            key={layout.id}
                            onClick={() => onLayoutChange(layout.id)}
                            className={`
                        flex items-center gap-2 px-3 py-2 rounded-md text-sm font-medium transition-all
                        border border-transparent
                        ${currentLayout === layout.id
                                    ? 'bg-discord-accent text-white shadow-md'
                                    : 'bg-discord-bg-primary text-discord-text-muted hover:bg-discord-bg-card hover:text-white'
                                }
                    `}
                        >
                            <Icon className="w-4 h-4" />
                            {layout.label}
                        </button>
                    );
                })}
            </div>
        </div>
    );
};

export default LayoutSelector;
