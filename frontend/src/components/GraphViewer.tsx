import React, { useEffect, useRef } from 'react';
import CytoscapeComponent from 'react-cytoscapejs';
import cytoscape from 'cytoscape';
import dagre from 'cytoscape-dagre';

cytoscape.use(dagre);

interface GraphViewerProps {
    elements: any[];
    layout: string;
}

const GraphViewer: React.FC<GraphViewerProps> = ({ elements, layout }) => {
    const cyRef = useRef<cytoscape.Core | undefined>(undefined);

    useEffect(() => {
        if (cyRef.current) {
            const cy = cyRef.current;

            // Updated layout options for Dagre (Hierarchical)
            const layoutOptions = layout === 'dagre' ? {
                name: 'dagre',
                rankDir: 'TB', // Top to Bottom
                ranker: 'network-simplex',
                animate: true,
                animationDuration: 500,
                fit: true,
                padding: 50,
                spacingFactor: 1.2,
                nodeDimensionsIncludeLabels: true,
            } : {
                name: layout,
                animate: true,
                animationDuration: 500,
                fit: true,
                padding: 50,
            };

            cy.layout(layoutOptions).run();
        }
    }, [layout, elements]);

    const stylesheet: any[] = [
        {
            selector: 'node',
            style: {
                'background-color': 'data(color)', // Use dynamic color from backend
                'label': 'data(label)',
                'color': '#ffffff',
                'text-valign': 'center',
                'text-halign': 'center',
                'font-size': '12px',
                'width': 'mapData(weight, 1, 10, 30, 80)', // Dynamic sizing
                'height': 'mapData(weight, 1, 10, 30, 80)',
                'text-outline-width': 2,
                'text-outline-color': '#5865F2',
                'text-wrap': 'wrap',
                'text-max-width': '80px',
            }
        },
        {
            selector: 'node[type="root"]', // Special style for root
            style: {
                'width': 100,
                'height': 100,
                'font-size': '16px',
                'font-weight': 'bold',
                'border-width': 3,
                'border-color': '#FFF',
            }
        },
        {
            selector: 'node[type="category"]', // Special style for categories
            style: {
                'width': 70,
                'height': 70,
                'font-size': '14px',
                'border-width': 2,
                'border-color': '#EEE',
            }
        },
        // Cluster styling (Compound nodes)
        {
            selector: '$node > node', // Parent nodes (clusters)
            style: {
                'background-color': 'rgba(59, 130, 246, 0.1)', // Light blue background
                'border-width': 1,
                'border-color': '#3B82F6',
                'shape': 'roundrectangle',
                'text-valign': 'top',
                'text-halign': 'center',
                'font-size': '14px',
                'font-weight': 'bold',
                'color': '#3B82F6',
                'text-margin-y': -10,
            }
        },
        {
            selector: 'edge',
            style: {
                'width': 2,
                'line-color': '#40444b',
                'target-arrow-color': '#40444b',
                'target-arrow-shape': 'triangle',
                'curve-style': 'bezier',
                // 'label': 'data(label)', // Hide label by default for cleaner look
                'font-size': '10px',
                'color': '#b5bac1',
                'text-rotation': 'autorotate',
                'text-background-color': '#1e1f22',
                'text-background-opacity': 1,
                'text-background-padding': '3px',
                'arrow-scale': 1.2,
            }
        }
    ];

    return (
        <div className="w-full h-full bg-[#1e1f22] rounded-xl overflow-hidden shadow-inner relative">
            <CytoscapeComponent
                elements={CytoscapeComponent.normalizeElements(elements)}
                style={{ width: '100%', height: '100%' }}
                stylesheet={stylesheet}
                cy={(cy: cytoscape.Core) => {
                    cyRef.current = cy;
                    cy.maxZoom(5);
                    cy.minZoom(0.1);
                    // Add some initial padding/fit on load
                    cy.fit();
                }}
            />
            {elements.length === 0 && (
                <div className="absolute inset-0 flex items-center justify-center text-gray-500 pointer-events-none">
                    <span className="opacity-50">Graph visualization will appear here</span>
                </div>
            )}
        </div>
    );
};

export default GraphViewer;
