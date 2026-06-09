"""
DABC Wallet Analyzer - Main Analysis Module
===========================================

Professional-grade analyzer for Drooling Ape Bus Club wallet assets.
"""

import requests
import json
import time
import logging
import os
from typing import Dict, List, Optional
from datetime import datetime

from .config import Config
from .exceptions import APIError, DirectoryNotFoundError, WalletNotFoundError


class DABCWalletAnalyzer:
    """
    Professional DABC wallet analyzer with comprehensive asset detection.
    
    Features:
    - Complete wallet asset retrieval with pagination support
    - Accurate DABC asset identification and quantification
    - Professional reporting with detailed breakdowns
    - Robust error handling and retry mechanisms
    - Configurable API settings and timeouts
    """
    
    def __init__(self, wallet_address: str, config: Optional[Config] = None):
        """
        Initialize the DABC Wallet Analyzer.
        
        Args:
            wallet_address: Bitcoin wallet address to analyze
            config: Optional configuration object
        """
        self.wallet_address = wallet_address
        self.config = config or Config()
        self.config.validate()
        
        # Set up logging
        self._setup_logging()
        
        # Load DABC assets directory
        self.dabc_assets = self._load_dabc_directory()
        
        self.logger.info(f"DABC Analyzer initialized for wallet: {wallet_address}")
        self.logger.info(f"Loaded {len(self.dabc_assets)} DABC assets from directory")
    
    def _setup_logging(self):
        """Configure logging for the analyzer."""
        self.logger = logging.getLogger(__name__)
        
        # Avoid duplicate handlers
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(self.config.log_format)
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
            self.logger.setLevel(getattr(logging, self.config.log_level))
    
    def _load_dabc_directory(self) -> set:
        """Load DABC asset names from directory file."""
        assets_file = self.config.assets_directory
        
        try:
            with open(assets_file, 'r', encoding='utf-8') as f:
                assets = {line.strip() for line in f if line.strip()}
            
            if not assets:
                raise DirectoryNotFoundError(f"No assets found in {assets_file}")
            
            return assets
            
        except FileNotFoundError:
            raise DirectoryNotFoundError(
                f"DABC assets directory file not found: {assets_file}. "
                f"Please ensure the file exists and contains the DABC asset list."
            )
        except Exception as e:
            raise DirectoryNotFoundError(f"Error loading DABC directory: {str(e)}")
    
    def _make_api_request(self, endpoint: str) -> Dict:
        """Make API request with retry logic and error handling."""
        for attempt in range(self.config.api_retries):
            try:
                url = f"{self.config.api_base_url}{endpoint}"
                self.logger.debug(f"Making API request to: {url}")
                
                response = requests.get(url, timeout=self.config.api_timeout)
                response.raise_for_status()
                
                return response.json()
                
            except requests.exceptions.RequestException as e:
                self.logger.warning(
                    f"API request failed (attempt {attempt + 1}/{self.config.api_retries}): {e}"
                )
                if attempt < self.config.api_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff
                    time.sleep(wait_time)
                else:
                    raise APIError(f"Failed to fetch data after {self.config.api_retries} attempts: {e}")
        
        return {}
    
    def get_wallet_balances(self) -> List[Dict]:
        """
        Fetch complete wallet balances from TokenScan API with pagination support.
        
        Returns:
            List of asset dictionaries with balance information
        """
        all_balances = []
        page = 1
        
        try:
            while True:
                # Make paginated request
                endpoint = f"/api/balances/{self.wallet_address}?page={page}&limit={self.config.max_page_size}"
                response_data = self._make_api_request(endpoint)
                
                if 'data' in response_data and response_data['data']:
                    current_batch = response_data['data']
                    all_balances.extend(current_batch)
                    
                    self.logger.info(
                        f"Retrieved {len(current_batch)} assets from page {page} "
                        f"(total: {len(all_balances)})"
                    )
                    
                    # Check if we got a full page
                    if len(current_batch) < self.config.max_page_size:
                        break
                    
                    page += 1
                    time.sleep(self.config.api_delay)  # Rate limiting
                else:
                    break
            
            self.logger.info(f"Successfully retrieved {len(all_balances)} total assets")
            return all_balances
            
        except APIError:
            # If pagination fails, try simple request as fallback
            self.logger.warning("Paginated request failed, trying simple request...")
            
            try:
                endpoint = f"/api/balances/{self.wallet_address}"
                response_data = self._make_api_request(endpoint)
                
                if 'data' in response_data and response_data['data']:
                    self.logger.info(f"Retrieved {len(response_data['data'])} assets (no pagination)")
                    return response_data['data']
                else:
                    raise WalletNotFoundError(f"No assets found for wallet: {self.wallet_address}")
                    
            except APIError as e:
                raise APIError(f"Both paginated and simple API requests failed: {e}")
    
    def filter_dabc_assets(self, wallet_balances: List[Dict]) -> List[Dict]:
        """
        Filter wallet balances to identify DABC assets.
        
        Args:
            wallet_balances: List of all wallet asset balances
            
        Returns:
            List of DABC asset holdings with quantities and values
        """
        dabc_holdings = []
        
        for balance in wallet_balances:
            asset_name = balance.get('asset', '')
            if asset_name in self.dabc_assets:
                dabc_holdings.append(balance)
                self.logger.debug(f"Found DABC asset: {asset_name}")
        
        self.logger.info(f"Identified {len(dabc_holdings)} DABC assets in wallet")
        return dabc_holdings
    
    def calculate_totals(self, dabc_holdings: List[Dict]) -> Dict:
        """
        Calculate total values and statistics for DABC holdings.
        
        Args:
            dabc_holdings: List of DABC asset holdings
            
        Returns:
            Dictionary with summary statistics
        """
        total_btc = 0.0
        total_usd = 0.0
        total_xcp = 0.0
        total_tokens = 0.0
        
        for holding in dabc_holdings:
            # Parse quantities and values safely
            try:
                quantity = float(holding.get('quantity', '0'))
                total_tokens += quantity
                
                estimated_value = holding.get('estimated_value', {})
                if estimated_value:
                    total_btc += float(estimated_value.get('btc', '0'))
                    total_usd += float(estimated_value.get('usd', '0'))
                    total_xcp += float(estimated_value.get('xcp', '0'))
            except (ValueError, TypeError) as e:
                self.logger.warning(f"Error parsing values for {holding.get('asset', 'Unknown')}: {e}")
                continue
        
        return {
            'unique_assets': len(dabc_holdings),
            'total_tokens': total_tokens,
            'estimated_total_btc': total_btc,
            'estimated_total_usd': total_usd,
            'estimated_total_xcp': total_xcp
        }
    
    def generate_report(self, dabc_holdings: List[Dict], totals: Dict) -> str:
        """
        Generate comprehensive analysis report.
        
        Args:
            dabc_holdings: List of DABC asset holdings
            totals: Summary statistics
            
        Returns:
            Formatted report string
        """
        report = []
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
        
        # Header
        report.append("=" * 100)
        report.append("DROOLING APE BUS CLUB (DABC) WALLET ANALYSIS REPORT")
        report.append("=" * 100)
        report.append(f"Analysis Date: {timestamp}")
        report.append(f"Wallet Address: {self.wallet_address}")
        report.append(f"Total DABC Assets in Collection: {len(self.dabc_assets)}")
        report.append("")
        
        # Executive Summary
        report.append("📊 EXECUTIVE SUMMARY")
        report.append("-" * 50)
        report.append(f"Unique DABC Assets Owned: {totals['unique_assets']}")
        report.append(f"Total Token Quantity: {totals['total_tokens']:,.8f}")
        report.append(f"Collection Coverage: {(totals['unique_assets']/len(self.dabc_assets)*100):.2f}%")
        report.append("")
        
        # Value Summary
        report.append("💰 ESTIMATED VALUE SUMMARY")
        report.append("-" * 50)
        report.append(f"Total BTC Value: {totals['estimated_total_btc']:,.8f}")
        report.append(f"Total USD Value: ${totals['estimated_total_usd']:,.2f}")
        report.append(f"Total XCP Value: {totals['estimated_total_xcp']:,.8f}")
        report.append("")
        
        if not dabc_holdings:
            report.append("❌ NO DABC ASSETS FOUND")
            report.append("-" * 50)
            report.append("This wallet does not contain any Drooling Ape Bus Club assets.")
            report.append("Please verify:")
            report.append("• Wallet address is correct")
            report.append("• Wallet contains Counterparty assets")
            report.append("• Assets are properly indexed by TokenScan")
            return "\\n".join(report)
        
        # Detailed Asset Breakdown
        report.append("🎯 DETAILED ASSET BREAKDOWN")
        report.append("-" * 100)
        
        # Sort by quantity (descending) then by name
        sorted_holdings = sorted(
            dabc_holdings,
            key=lambda x: (float(x.get('quantity', '0')), x.get('asset', '')),
            reverse=True
        )
        
        for i, holding in enumerate(sorted_holdings, 1):
            asset_name = holding.get('asset', 'Unknown')
            quantity = holding.get('quantity', '0')
            description = holding.get('description', 'N/A')
            
            estimated_value = holding.get('estimated_value', {})
            btc_value = estimated_value.get('btc', '0') if estimated_value else '0'
            usd_value = estimated_value.get('usd', '0') if estimated_value else '0'
            xcp_value = estimated_value.get('xcp', '0') if estimated_value else '0'
            
            report.append(f"{i:3d}. {asset_name}")
            report.append(f"     Quantity: {quantity}")
            
            # Show values if available
            try:
                if float(btc_value) > 0 or float(usd_value) > 0:
                    report.append(f"     Estimated Value: {btc_value} BTC | ${usd_value} USD | {xcp_value} XCP")
                else:
                    report.append(f"     Estimated Value: Not Available")
            except (ValueError, TypeError):
                report.append(f"     Estimated Value: Not Available")
            
            if description and description != 'N/A' and len(description) < 100:
                report.append(f"     Description: {description}")
            report.append("")
        
        # Multiple Quantity Assets
        multi_quantity_assets = [h for h in dabc_holdings if float(h.get('quantity', '0')) > 1]
        if multi_quantity_assets:
            report.append("🔢 ASSETS WITH MULTIPLE QUANTITIES")
            report.append("-" * 50)
            for holding in sorted(multi_quantity_assets, key=lambda x: float(x.get('quantity', '0')), reverse=True):
                asset_name = holding.get('asset', 'Unknown')
                quantity = holding.get('quantity', '0')
                report.append(f"• {asset_name}: {quantity} tokens")
            report.append("")
        
        # Footer
        report.append("=" * 100)
        report.append("Report generated by DABC Wallet Analyzer v1.0.0")
        report.append("For more information visit: https://github.com/dabc/wallet-analyzer")
        report.append("=" * 100)
        
        return "\n".join(report)
    
    def analyze(self) -> str:
        """
        Perform complete wallet analysis.
        
        Returns:
            Comprehensive analysis report
        """
        try:
            self.logger.info(f"Starting DABC analysis for wallet: {self.wallet_address}")
            
            # Get wallet balances
            wallet_balances = self.get_wallet_balances()
            
            # Filter for DABC assets
            dabc_holdings = self.filter_dabc_assets(wallet_balances)
            
            # Calculate totals
            totals = self.calculate_totals(dabc_holdings)
            
            # Generate report
            report = self.generate_report(dabc_holdings, totals)
            
            self.logger.info("Analysis completed successfully")
            return report
            
        except Exception as e:
            error_msg = f"❌ Analysis failed: {str(e)}"
            self.logger.error(error_msg)
            raise
    
    def save_report(self, report: str, filename: Optional[str] = None) -> str:
        """
        Save analysis report to file.
        
        Args:
            report: Report content to save
            filename: Optional custom filename
            
        Returns:
            Path to saved file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"dabc_analysis_{timestamp}.txt"
        
        # Ensure output directory exists
        os.makedirs(self.config.output_directory, exist_ok=True)
        
        filepath = os.path.join(self.config.output_directory, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(report)
            
            self.logger.info(f"Report saved to: {filepath}")
            return filepath
            
        except Exception as e:
            raise APIError(f"Failed to save report: {e}")